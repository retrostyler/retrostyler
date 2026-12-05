# Engineering evidence — Arham Aqeel

A curated index of public implementation work and verifiable engineering checks. Snapshot: **December 5, 2026**. Results refer to the linked commits and CI runs, not a claim that all software is production-ready.

| Repository | Verified named tests | Evidence |
| --- | ---: | --- |
| AI Workstation and reliability labs | 35 | [CI](https://github.com/retrostyler/Self-Hosted-AI-Workstation/actions/runs/47560323786) |
| ThriftX | 266 application + 7 core security | [CI](https://github.com/retrostyler/thriftx-ecommerce-marketplace/actions/runs/47543579446) |
| Player Journey Visualizer | 6 Python + 3 JavaScript | [CI](https://github.com/retrostyler/User-tracking-open-world/actions/runs/47560900937) |
| Clinical Intake | 5 | [CI](https://github.com/retrostyler/clinical-intake/actions/runs/47545011956) |
| **Total** | **322** | Additional Firebase rules checks excluded from this count |

## 1. Local AI engineering

**Problem:** local model availability alone does not establish reliable application behavior.

**Implementation:** inference benchmark harness; agent runtime with validated tools, approval scopes, execution budgets and structured results; a SQLite-backed synthetic approval workspace; BM25 retrieval and exact quote validation; Python AST review with stable finding baselines.

**Evidence:** 5/5 scripted agent scenarios; 6/6 labeled retrieval scenarios; Recall@3 and MRR both 1.0 on the small synthetic corpus. Local Ollama adapters are included; actual model quality, hardware throughput and real-world generalization are unverified.

[Source and run instructions](https://github.com/retrostyler/Self-Hosted-AI-Workstation) · [Evaluation report artifact](https://github.com/retrostyler/Self-Hosted-AI-Workstation/actions/runs/47545182649)

## 2. Product engineering and commerce integrity

**Problem:** a multi-role marketplace needs consistent prices, payment state, permissions and fulfillment.

**Implementation:** server-derived checkout prices; authenticated payment intent ownership; signature and captured-payment checks; atomic inventory and order writes; webhook authentication; Firestore/Storage authorization tests; dependency maintenance.

**Evidence:** production build, application tests, security tests, rules emulators and production npm audit passed in the linked run. The npm audit is time-specific and does not establish full security. Historical data, live payment flows, refund reconciliation, production configuration, coupon and multi-seller checkout behavior still need validation or further implementation.

[Marketplace](https://github.com/retrostyler/thriftx-ecommerce-marketplace) · [Security change](https://github.com/retrostyler/thriftx-ecommerce-marketplace/pull/1) · [Rollout guide](https://github.com/retrostyler/thriftx-ecommerce-marketplace/blob/main/docs/security-rollout.md)

The [synthetic benchmark example](https://github.com/retrostyler/Self-Hosted-AI-Workstation/tree/main/examples) demonstrates report format and consistency checks; it is not a GPU measurement.

## 3. Reproducible telemetry

**Problem:** gameplay event tables are difficult to inspect in spatial and temporal context.

**Implementation:** Parquet ingestion, timestamp controls, coordinate conversion, path downsampling, heatmap aggregation and static React replay.

**Evidence:** six fictional matches, 156 rows, no out-of-bounds synthetic coordinates, deterministic generated assets checked in and verified in CI. The current tree and verified build contain only generated telemetry and schematic backgrounds. Historical commits and earlier deployments may still contain original assets; redistribution rights remain unverified.

[Source](https://github.com/retrostyler/User-tracking-open-world) · [Synthetic-only build change](https://github.com/retrostyler/User-tracking-open-world/pull/3)

## 4. Privacy-conscious workflow design

**Problem:** a demonstration should not expose real patient transcripts or pretend to provide clinical care.

**Implementation:** fictional-input acknowledgment, deterministic structured interview, isolated expiring sessions, explicit deletion, safe browser rendering and no external model requests.

**Evidence:** five passing workflow/privacy tests. Not for real patients, emergency triage or clinical deployment.

[Source](https://github.com/retrostyler/clinical-intake)

## Explore the showcase

The static showcase is under [docs/](docs/). To preview it locally, run `python -m http.server 8000 --directory docs --bind 127.0.0.1` and open http://127.0.0.1:8000. To publish, enable GitHub Pages for main /docs in repository Settings. Publication is not confirmed.

[Full portfolio](https://arhamaqeel.vercel.app/)
