# Geograph Perception Encoder Processor

A distributed processing worker that computes image and title CLIP-style embeddings for the [Geograph Britain and Ireland](https://www.geograph.org.uk/) project using Meta's Perception Encoder (`PE-Core-B16-224`).

The processed embeddings are sent back to the central Geograph repository to build an open dataset for downstream research, classification, and landscape analysis.

## Overview & Architecture

* **Preloaded Model Weights:** To minimize container startup times and avoid hitting Hugging Face rate limits when spinning up multiple worker instances, the model weights (`facebook/PE-Core-B16-224`) are downloaded **once** during the Docker build process via `pe_download_model.py`.
* **Distributed Workers:** Each instance dynamically computes a unique identifier (supporting Kubernetes, Docker, and Colab environments) to divide tasks safely across concurrent workers.
* **Batch Processing:** Fetches image metadata/URLs, runs local preprocessing and tokenization, extracts image/text embeddings, and uploads base64-encoded binary float32 vectors back to Geograph.

---

## Technical Specifications

| Parameter | Value |
| --- | --- |
| **Base Image** | `pytorch/pytorch:2.8.0-cuda12.9-cudnn9-runtime` |
| **Target Model** | `facebook/PE-Core-B16-224` |
| **Python Version** | `3.11.5` |
| **Default Runtime** | CUDA (falls back to CPU if unavailable) |

---

## Configuration & Environment Variables

You can tune the processing batch size and iteration loops via environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `LOOPS` | `100` | Number of batch processing loops to execute before exiting. |
| `BATCH` | `250` | Number of image items requested per batch loop. |
| `HF_HOME` | `/root/.hf_cache` | Path where Hugging Face model cache is located inside the image. |

---

## Local Setup & Development

### 1. Using Conda

You can replicate the execution environment locally using the provided `environment.yml` file:

```bash
conda env create -f environment.yml
conda activate clip-the-landscape
pip install -r requirements.txt

```

### 2. Manual Execution

To run the processor script manually outside of Docker:

```bash
python pe_download_model.py
python pe_model_geograph_processor.py

```

---

## Docker Usage

### Precompiled Image (Recommended)

Prebuilt GPU-enabled, and CPU-only, images are available directly on Docker Hub:

👉 **[geograph/pe-processor on Docker Hub](https://hub.docker.com/r/geograph/pe-processor)**

To pull and run the latest image:

```bash
docker pull geograph/pe-processor:v1.1-cuda

# docker pull geograph/pe-processor:v1.53 for CPU only

docker run --gpus all \
  -e LOOPS=500 \
  -e BATCH=250 \
  geograph/pe-processor:v1.1-cuda

```

### Local Build

If you prefer building the image locally (this will download and cache the model weights into the container image layer):

```bash
docker build -t geograph-pe-processor:latest .

docker run --gpus all \
  -e LOOPS=500 \
  -e BATCH=250 \
  geograph-pe-processor:latest

```

---

## Release History

* **v1.6** — Upgraded to a GPU-capable PyTorch base image (`pytorch/pytorch:2.8.0-cuda12.9-cudnn9-runtime`).
* **v1.53** — Finalized offline model pre-downloading inside the Docker image to bypass Hugging Face rate limits across distributed nodes.
* **v1.0** — Initial working CPU-only container release.

---

(AI Generated from Resposity Files)
