# Service reliability (local, single machine, CPU)

The service code is not part of the public repository.

## Checked
- Same predictions as Phase 20 on 127/127 validation images, host and container.
- 1205 tests passed in the repository's pytest run (report dated 2026-12-30,
  private commit 7ab8bd3). Service test files cover the app, zero-shot
  scoring, worker restart (fake worker) and service limits.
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

## Planned fixes (not implemented)
- Separate liveness and readiness checks; readiness fails if the worker is down.
- Limit request bodies before buffering; limit connections; add read timeouts.
- Keep worker errors and tracebacks in server logs, not in client replies.
- Test memory pressure and container crash recovery. The container run used a
  6 GB limit; the worker check itself runs only before a request.
- Pin the base image by digest and dependencies by hash.

## Deployment classification
A local, single-machine engineering demonstration. It has had functional,
reliability and resource testing. Load was measured with up to 8 concurrent
requests before the queue limit was added; rejection under real concurrency was
not tested. It has not had security hardening, production load testing or
distributed deployment validation. It is not intended for exposure to untrusted
networks. Authentication, TLS, rate limiting, connection controls and
monitoring remain outstanding.

## Environment (read at documentation time, not recorded with the test run)
- OS: Linux Mint 22.3
- Service and test Python: Python 3.12.3
- Worker Python: Python 3.12.3
- Test framework: pytest 9.2.0
- Container runtime: Docker version 29.10.2, build 57d3ebd
