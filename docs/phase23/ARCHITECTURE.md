# Architecture (local weather demo)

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
  F[PE-Core-B-16 weights, outside the image] --> WP
```

The service code is not part of the public repository.
