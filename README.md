# Abolfazl Ranjbaran

ML engineer and C++ developer. Both halves of my work are built the same way:
tagged releases, CI that actually gates merges, numbers you can re-run, and
demos that open in a browser.

- **Machine-Learning** — production-shaped ML portfolio (20 tagged releases):
  [repo](https://github.com/Abolfazlrwm/Machine-Learning) ·
  [docs](https://abolfazlrwm.github.io/Machine-Learning/) ·
  [site](https://abolfazlrwm-ml-portfolio.vercel.app) ·
  [Persian RAG demo](https://huggingface.co/spaces/Abol0pati/farsi-rag-assistant) ·
  [TinyGPT in your browser](https://huggingface.co/spaces/Abol0pati/tiny-gpt-fa)
- **Car-Rental-System** — a complete rental desk in dependency-free C++17:
  [repo](https://github.com/Abolfazlrwm/Car-Rental-System) ·
  [live demo](https://abolfazlrwm.github.io/Car-Rental-System/demo.html)
- **MyGit** — a tiny version control system built from scratch in C++17:
  [repo](https://github.com/Abolfazlrwm/My-Git) ·
  [latest release](https://github.com/Abolfazlrwm/My-Git/releases/latest)
- **Contact:** ranjbaran.ar85@gmail.com

## Featured work

### `Machine-Learning`

| Project | What makes it interesting | Headline number |
|---|---|---|
| **Persian RAG assistant** | E5 + FAISS fused with a from-scratch BM25 via RRF; bilingual query expansion, injection guardrails, semantic cache, SSE streaming | Hybrid **Hit@1 = 0.967** · re-rank lifts Hit@1 **0.81 → 0.92** |
| **TinyGPT** | Reverse-mode autograd engine + transformer + Adam in **raw NumPy** — no PyTorch; runs in-browser via WASM | **249k params**, 65 s CPU training, grad-check ~1e-10 |
| **AI-text detector** | TF-IDF + stylometric features (SVM vs NB vs LR) | ROC-AUC **0.964** |
| **Stock movement ML** | Walk-forward, leakage-free backtest with costs | **+25.45%** / 696 OOS days — and an honest **ROC-AUC 0.53**, published on purpose |
| **Recommender / SMS spam** | CF + ALS from scratch · TF-IDF + GridSearchCV baseline | RMSE **0.875** · Accuracy **0.975** |
| **Serving layer** | One FastAPI contract over all families: OpenAPI, SSE, per-stage Prometheus metrics | 320+ tests in CI, 93% measured coverage |

**Engineering decisions are written down:** [11 ADRs](https://abolfazlrwm.github.io/Machine-Learning/adr/) — why RRF, why a contract test pins the embedding dimensions (a real 768-vs-384 drift incident), why CI runs network-free, why the unflattering numbers stay published.

### `Car-Rental-System`

A car-rental desk with no third-party libraries: the AVL tree, hash table,
priority queue and doubly linked list it runs on are written by hand, and so
are the PNG encoder, the PDF writer and the SHA-256 behind the salted logins.
Booking rules are enforced the way a real desk enforces them — date-overlap
rejection, a waitlist that auto-books freed windows, driving-license expiry
checks, odometer-based service intervals — and every privileged action lands
in an append-only audit trail.

- 5,650 checks green on every push: gcc + clang on Linux, MSVC on Windows,
  CMake/ctest on all three, ASan/UBSan, coverage, clang-format enforcement
- The same `mainApp.cpp` compiled to WebAssembly runs in the browser —
  log in as `admin / manager123` and run option 10; the CSV/JSON reports the
  program writes arrive under the terminal as downloads
- Releases for Windows / Linux / macOS / static Android (Termux-ready) /
  Windows-on-ARM / browser:
  [latest release](https://github.com/Abolfazlrwm/Car-Rental-System/releases/latest)
- The [changelog](https://github.com/Abolfazlrwm/Car-Rental-System/blob/main/CHANGELOG.md)
  documents every release since v1.0, including the v1.0 → v2.0 rebuild story
  (fixed segfaults, memory leaks, an income double-count)

### `MyGit`

A version control system written to learn why git is shaped the way it is —
about 6,000 lines of C++17 with no third-party libraries, down to the SHA-256
in `src/SHA256.cpp`, the LCS-based diff and the three-way merge engine.
Branches and tags are one-line ref files, HEAD is symbolic, and the daily
loop runs end to end: rename-aware three-way merges with git-style conflict
markers, `revert` and `cherry-pick` over the same engine, `grep`, `blame`,
`stash`, `pre-commit`/`post-commit` hooks, local remotes with
`push`/`fetch`/`pull` and a `clone` — file names with spaces included,
since the format 2 index shipped with a self-upgrading migration. What is
still missing is written down too: the README leads with the limitations
(no network transport, no packfiles), and the
[changelog](https://github.com/Abolfazlrwm/My-Git/blob/main/CHANGELOG.md)
tracks the hash function's history from `std::hash` to FNV-1a to SHA-256.

- 649 end-to-end checks in a plain bash script — one demands the object
  store name files exactly like an independent `sha256sum`, another replays
  the same-second commit-id collision `ctime()` used to allow, a battery
  pins the merge (auto-resolutions, conflict markers, abort semantics), and
  one runs the whole daily loop over file names with spaces, both directions
  of the index migration included
- `diff` groups edits into git-style `@@` hunks with real SGR colors on a
  tty, and every number in docs/BENCHMARKS.md is re-measurable with the
  committed harness against git on the same machine
- CI gates every push on gcc + clang (Linux), MinGW g++ and an MSVC compile
  check (Windows), clang (macOS) plus an ASan/UBSan run of the whole suite;
  releases attach binaries for all four platforms plus a static Android
  arm64 build (NDK, Termux-ready):
  [latest release](https://github.com/Abolfazlrwm/My-Git/releases/latest)
<!--
Every number above is reproducible from committed code and seeds —
see each repository's README and CI logs.
-->
