import numpy as np
import pytest

from module16 import (
    NumpySimpleRNN, build_vocabulary, causal_attention_mask, cosine_similarity,
    encode_text, pad_sequences, scaled_dot_product_attention, search_documents,
    sinusoidal_position_encoding, tfidf_matrix, tokenize,
)


def test_tokenization_vocabulary_and_encoding_are_deterministic():
    assert tokenize("Nairobi's water, WATER! 2026") == ["nairobi's", "water", "water", "2026"]
    vocab = build_vocabulary(["red blue", "blue green"])
    assert vocab["<PAD>"] == 0 and vocab["<UNK>"] == 1
    assert vocab["blue"] == 2
    np.testing.assert_array_equal(encode_text("blue unknown", vocab), [2, 1])


def test_padding_returns_mask_and_handles_empty_sequences():
    values, mask = pad_sequences([[4, 5], [6]], max_length=3)
    np.testing.assert_array_equal(values, [[4, 5, 0], [6, 0, 0]])
    np.testing.assert_array_equal(mask, [[1, 1, 0], [1, 0, 0]])
    empty, empty_mask = pad_sequences([[]])
    assert empty.shape == (1, 1) and empty_mask.sum() == 0


def test_tfidf_and_lexical_search_rank_relevant_document():
    documents = ["rainfall and river flooding", "urban bus transport", "drought and crop stress"]
    matrix, vocabulary, idf = tfidf_matrix(documents)
    assert matrix.shape == (3, len(vocabulary))
    assert idf.shape == (len(vocabulary),)
    similarities = cosine_similarity(np.array([1.0, 0.0]), np.array([[1.0, 0.0], [0.0, 1.0]]))
    np.testing.assert_allclose(similarities, [1.0, 0.0])
    ranking = search_documents("river flooding", documents, top_k=2)
    assert ranking[0][0] == 0
    assert ranking[0][1] > ranking[1][1]


def test_attention_masks_keys_and_is_numerically_stable():
    q = np.array([[1.0, 0.0], [0.0, 1.0]])
    output, weights = scaled_dot_product_attention(q, q, q)
    np.testing.assert_allclose(weights.sum(axis=1), [1.0, 1.0])
    assert output.shape == q.shape
    masked_output, masked_weights = scaled_dot_product_attention(q, q, q, mask=[[True, False], [False, False]])
    np.testing.assert_allclose(masked_weights, [[1, 0], [0, 0]])
    np.testing.assert_allclose(masked_output[1], [0, 0])


def test_position_encoding_and_causal_mask():
    encoding = sinusoidal_position_encoding(5, 7)
    assert encoding.shape == (5, 7)
    assert not np.allclose(encoding[0], encoding[1])
    mask = causal_attention_mask(3)
    np.testing.assert_array_equal(mask, [[True, False, False], [True, True, False], [True, True, True]])


def test_simple_rnn_forward_pass_and_initial_state():
    x = np.ones((2, 4, 3))
    model = NumpySimpleRNN(3, 5, random_state=4)
    states, final_state = model.forward(x)
    assert states.shape == (2, 4, 5)
    np.testing.assert_allclose(final_state, states[:, -1, :])
    _, seeded = model.forward(x, initial_state=np.ones((2, 5)))
    assert not np.allclose(seeded, final_state)


def test_text_and_sequence_utilities_reject_invalid_inputs():
    with pytest.raises(ValueError):
        tokenize(1)
    with pytest.raises(ValueError):
        pad_sequences([[1.0]])
    with pytest.raises(ValueError):
        scaled_dot_product_attention(np.ones((2, 3)), np.ones((4, 2)), np.ones((4, 2)))
    with pytest.raises(ValueError):
        NumpySimpleRNN(2, 3).forward(np.ones((2, 3)))
