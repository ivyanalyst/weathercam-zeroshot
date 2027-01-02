# Architecture (local weather classification demo)

A local API service and a separate CPU inference worker. Zero-shot
classification: no training or fine-tuning.

## Processing pipeline
1. The service receives the request and applies validation and queue limits.
2. The worker decodes the image (JPEG, PNG or WebP, up to 25 million pixels),
   applies EXIF orientation and converts to RGB.
3. It resizes to 224 × 224 pixels (bilinear, aspect ratio not preserved) and
   normalises each channel with mean 0.5 and standard deviation 0.5.
4. The image encoder produces features, which the worker L2-normalises.
5. Five fixed text prompts (PROMPTS.md) are encoded once by the worker, at
   service startup.
6. The service compares image and prompt features: cosine similarity times the
   model's logit scale. It matched the Phase 20 predictions on all 127
   validation images.

Scores reflect relative model similarity. They are not calibrated
probabilities or confidence estimates.

## Runtime boundaries

```mermaid
flowchart LR
  C[Local client] -->|POST /weather| S
  subgraph SP[Service process]
    S[API: size and queue limits, request IDs]
    H[Zero-shot head: compare with five prompts, scores not calibrated]
  end
  subgraph WP[Worker process, CPU]
    I[EXIF rotation, 224 px squash resize, image encoder]
    T[Text encoder: five prompts, once at startup]
  end
  S -->|image| I
  I -->|image features| H
  T -->|prompt features and logit scale| H
  H -->|result| S
  F[PE-Core-B-16 weights, mounted from outside the container] --> WP
```

Weights are loaded by the worker and are not in the public repository.
The service code is private, so the service cannot be reproduced from the
public repository alone.
