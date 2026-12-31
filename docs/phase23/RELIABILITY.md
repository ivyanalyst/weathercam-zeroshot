# Service reliability (local, single machine, CPU)

The service code is not part of the public repository.

## Checked
- Same predictions as Phase 20 on 127/127 validation images, host and container.
- 1205 tests passed.
- Bad, unsupported or oversized images are rejected (container checks).
- Body size and type errors, and restart after a killed worker (manual, host).
- Crash, hang and memory-error restart (tests with a fake worker).
- Queue-full 503 (test with the limit set to 0).
- Clean --no-cache build.

## Resources
About 1.3 to 1.6 images/s for ordinary requests; 0.9 for large synthetic images.
Worker memory: about 2.1 GB idle, 3.8 GB peak. Load figures were measured on
the host before the queue limit was added.

## Known issues
- No authentication, TLS or rate limiting. Local use only.
- /health returns 200 when the worker is down.
- A failed worker restarts only on the next request, which waits for loading.
- The queue limit covers /weather only; bodies are read into memory first, with
  no limit on connections or slow uploads.
- 503 under real concurrency was not tested.
- 502 replies include the worker's error text; startup failures print a traceback.
- The worker memory limit is checked before a request, not during it.
- Crash and restart were not tested in the container; no restart policy.
- Base image not pinned by digest or re-pulled; packages not hash-pinned.
- Repeatability was checked on one machine only.
