# Stage 4: Engineering and deployment

> **Teaching status:** Modules 21–23 are curriculum outlines only. Their complete lesson guides, labs, solutions and assessments are still to be developed. See the [development status](development-status.md).

This stage teaches how to move from an experiment to a reliable service. Production quality includes data contracts, testing, observability, security, rollback and operational ownership, not only a running prediction endpoint.

## Module 21: Data Engineering for Machine Learning

### Lessons
1. Data lifecycle and system architecture
2. Batch and streaming data
3. SQL and analytical data stores
4. Data ingestion and validation
5. ETL and ELT pipelines
6. Data versioning and lineage
7. Feature pipelines and point-in-time correctness
8. Orchestration and scheduling
9. Data quality monitoring
10. Privacy, access control and governance

**Lab:** Build a reproducible ingestion and validation pipeline for a public dataset.

**Exit evidence:** A documented pipeline with schema checks, logging, tests and data lineage.

## Module 22: MLOps and Production Deployment

### Lessons
1. ML system design and lifecycle
2. Reproducible environments and dependency management
3. Experiment tracking and model registries
4. Model packaging and artifact management
5. REST APIs and FastAPI
6. Docker and container fundamentals
7. Automated testing and continuous integration
8. Deployment strategies and rollback
9. Monitoring data, service and model behaviour
10. Drift, retraining and model governance
11. Security, secrets and access controls
12. Cost, reliability and service-level objectives

**Lab:** Package a trained model behind a tested API, containerise it and create a CI workflow.

**Exit evidence:** A service with documented setup, tests, health checks, model versioning and deployment instructions.

## Module 23: Model Compression and Inference Optimisation

### Lessons
1. Inference workloads and performance metrics
2. Benchmark design and measurement hygiene
3. Latency, throughput, concurrency and tail latency
4. Quantisation concepts and calibration
5. Post-training quantisation
6. Quantisation-aware training
7. Pruning and sparsity
8. Knowledge distillation
9. ONNX and runtime optimisation concepts
10. CPU, GPU and edge deployment trade-offs
11. Memory, batching and concurrency
12. Quality-performance trade-off analysis

**Lab:** Benchmark a baseline model and at least one compressed or optimised variant. Measure model quality, latency, throughput and memory under controlled conditions.

**Exit evidence:** An inference benchmark report that states hardware, software, workload, warm-up, repetitions and measurement limitations.

## Stage 4 integrated project: Production inference service

Deliver a model-serving application with:
- Versioned model artifact and documented provenance
- Data preprocessing consistent with training
- FastAPI prediction and health endpoints
- Input validation and structured error handling
- Automated unit and integration tests
- Docker packaging
- CI checks
- Benchmark script and performance report
- Monitoring and rollback plan
- Security and privacy notes

The service must not expose secrets, private training records or sensitive logs.
