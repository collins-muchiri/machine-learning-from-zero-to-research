"""Transparent text preprocessing, vectorisation and document retrieval tools."""
from __future__ import annotations

from collections import Counter
import re

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]
_TOKEN_PATTERN = re.compile(r"[\w]+(?:['’][\w]+)?", flags=re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Lowercase and extract Unicode word tokens while retaining contractions."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    return [match.group(0).casefold() for match in _TOKEN_PATTERN.finditer(text)]


def build_vocabulary(
    texts: list[str] | tuple[str, ...], *, min_frequency: int = 1, max_tokens: int | None = None
) -> dict[str, int]:
    """Create a stable vocabulary with PAD=0 and UNK=1 reserved."""
    if isinstance(min_frequency, bool) or not isinstance(min_frequency, int) or min_frequency < 1:
        raise ValueError("min_frequency must be a positive integer")
    if max_tokens is not None and (isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or max_tokens < 2):
        raise ValueError("max_tokens must be None or an integer of at least 2")
    counts: Counter[str] = Counter()
    for text in texts:
        counts.update(tokenize(text))
    words = [word for word, count in counts.items() if count >= min_frequency]
    words.sort(key=lambda word: (-counts[word], word))
    if max_tokens is not None:
        words = words[:max_tokens - 2]
    return {"<PAD>": 0, "<UNK>": 1, **{word: index + 2 for index, word in enumerate(words)}}


def encode_text(text: str, vocabulary: dict[str, int]) -> IntArray:
    """Map tokens to integer IDs, using ID 1 for unknown words."""
    if "<PAD>" not in vocabulary or vocabulary["<PAD>"] != 0 or vocabulary.get("<UNK>") != 1:
        raise ValueError("vocabulary must reserve <PAD>=0 and <UNK>=1")
    return np.asarray([vocabulary.get(token, 1) for token in tokenize(text)], dtype=np.int64)


def pad_sequences(
    sequences: list[object] | tuple[object, ...], *, max_length: int | None = None,
    padding: str = "post", truncating: str = "post", pad_value: int = 0,
) -> tuple[IntArray, IntArray]:
    """Pad integer sequences and return (tokens, valid-token mask), where mask=1 is real."""
    if padding not in {"pre", "post"} or truncating not in {"pre", "post"}:
        raise ValueError("padding and truncating must be 'pre' or 'post'")
    if max_length is not None and (isinstance(max_length, bool) or not isinstance(max_length, int) or max_length < 1):
        raise ValueError("max_length must be None or a positive integer")
    if isinstance(pad_value, bool) or not isinstance(pad_value, int):
        raise ValueError("pad_value must be an integer")
    converted: list[IntArray] = []
    for sequence in sequences:
        array = np.asarray(sequence)
        if array.ndim == 1 and array.size == 0:
            array = np.asarray([], dtype=np.int64)
        if array.ndim != 1 or not np.issubdtype(array.dtype, np.integer):
            raise ValueError("each sequence must be a one-dimensional integer array")
        converted.append(array.astype(np.int64, copy=True))
    width = max_length if max_length is not None else max(1, max((len(x) for x in converted), default=0))
    values = np.full((len(converted), width), pad_value, dtype=np.int64)
    mask = np.zeros((len(converted), width), dtype=np.int64)
    for row, sequence in enumerate(converted):
        kept = sequence[-width:] if truncating == "pre" else sequence[:width]
        start = width - len(kept) if padding == "pre" else 0
        values[row, start:start + len(kept)] = kept
        mask[row, start:start + len(kept)] = 1
    return values, mask


def tfidf_matrix(
    documents: list[str] | tuple[str, ...], *, vocabulary: dict[str, int] | None = None
) -> tuple[FloatArray, dict[str, int], FloatArray]:
    """Create L2-normalised count-times-smoothed-IDF features.

    The IDF convention is log((1 + n_documents)/(1 + document_frequency)) + 1.
    Vocabulary indices start at zero here because PAD/UNK are sequence concepts.
    """
    if vocabulary is None:
        counts: Counter[str] = Counter()
        for document in documents:
            counts.update(set(tokenize(document)))
        terms = sorted(counts)
        vocabulary = {term: index for index, term in enumerate(terms)}
    if len(set(vocabulary.values())) != len(vocabulary) or sorted(vocabulary.values()) != list(range(len(vocabulary))):
        raise ValueError("vocabulary indices must be unique and contiguous from zero")
    n_docs = len(documents)
    matrix = np.zeros((n_docs, len(vocabulary)), dtype=float)
    document_frequency = np.zeros(len(vocabulary), dtype=float)
    for row, document in enumerate(documents):
        tokens = tokenize(document)
        counts = Counter(tokens)
        for token, count in counts.items():
            if token in vocabulary:
                column = vocabulary[token]
                matrix[row, column] = count
                document_frequency[column] += 1
    idf = np.log((1.0 + n_docs) / (1.0 + document_frequency)) + 1.0
    matrix *= idf
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    matrix = np.divide(matrix, norms, out=np.zeros_like(matrix), where=norms > 0)
    return matrix, dict(vocabulary), idf


def cosine_similarity(query: object, documents: object) -> FloatArray:
    """Return cosine similarity between one query vector and document rows."""
    q, docs = np.asarray(query, dtype=float), np.asarray(documents, dtype=float)
    if q.ndim != 1 or docs.ndim != 2 or docs.shape[1] != q.size or q.size == 0:
        raise ValueError("query must be 1D and documents 2D with matching feature counts")
    if not np.isfinite(q).all() or not np.isfinite(docs).all():
        raise ValueError("vectors must contain only finite values")
    denominator = np.linalg.norm(docs, axis=1) * np.linalg.norm(q)
    return np.divide(docs @ q, denominator, out=np.zeros(docs.shape[0]), where=denominator > 0)


def search_documents(query: str, documents: list[str] | tuple[str, ...], *, top_k: int = 5) -> list[tuple[int, float]]:
    """Rank document indices by TF-IDF cosine similarity, highest score first."""
    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 1:
        raise ValueError("top_k must be a positive integer")
    if not documents:
        return []
    # Fit term weights on the indexed corpus only. The query must not
    # change document-frequency statistics for the documents being ranked.
    doc_matrix, vocabulary, idf = tfidf_matrix(list(documents))
    query_counts = Counter(tokenize(query))
    query_vector = np.zeros(len(vocabulary), dtype=float)
    for token, count in query_counts.items():
        column = vocabulary.get(token)
        if column is not None:
            query_vector[column] = count * idf[column]
    query_norm = np.linalg.norm(query_vector)
    if query_norm > 0.0:
        query_vector /= query_norm
    scores = cosine_similarity(query_vector, doc_matrix)
    order = np.argsort(-scores, kind="stable")[:top_k]
    return [(int(index), float(scores[index])) for index in order]
