# Abolfazl Ranjbaran

**Full-stack, AI & DevOps engineer** · Isfahan, Iran · Computer Science at Isfahan University of Technology (IUT)  
[فارسی](https://github.com/Abolfazlrwm/Abolfazlrwm/blob/main/README.fa.md) · [LinkedIn](https://www.linkedin.com/in/abolfazl-ranjbaran-8307b1353/) · [Hugging Face demos](https://huggingface.co/Abol0pati) · [Email](mailto:ranjbaran.ar85@gmail.com)

I build software for Persian speakers and the systems behind it. Two questions shape my work: can someone transcribe a voice message without uploading it, and what happens when two people try to book the same appointment?

## Selected projects

**[Nobat](https://github.com/Abolfazlrwm/nobat)** — A booking platform for Persian-speaking businesses. A customer picks a time on a Jalali calendar; the Laravel backend locks the staff record so two customers cannot claim the same slot. Vue 3 handles the booking flow, with a ZarinPal sandbox for payments.  
[Booking screen](https://github.com/Abolfazlrwm/nobat/blob/main/docs/screenshots/home.png)

**[Sokhan](https://github.com/Abolfazlrwm/sokhan)** — Turn a Persian voice message into text or subtitles. In the browser version the recording stays on your device; the self-hosted FastAPI service adds a searchable transcript archive.  
[Transcribe a sample](https://huggingface.co/spaces/Abol0pati/sokhan-fa-demo)

**[Machine Learning](https://github.com/Abolfazlrwm/Machine-Learning)** — Two ways to look inside a language model project: trace a Persian answer back to the passages retrieved by a hybrid search, or generate text with TinyGPT, a transformer with an automatic differentiation engine written in NumPy.  
[Persian RAG demo](https://huggingface.co/spaces/Abol0pati/farsi-rag-assistant) · [TinyGPT demo](https://huggingface.co/spaces/Abol0pati/tiny-gpt-fa)

**[DocuBot](https://github.com/Abolfazlrwm/docubot)** — Ask a question about uploaded PDFs and follow the answer back to the source page. Django and Celery handle ingestion; PostgreSQL text search and pgvector find passages, and the API streams the answer with citations.  
[Project docs](https://abolfazlrwm.github.io/docubot/)

**[FlowForge](https://github.com/Abolfazlrwm/flowforge)** — A workflow engine for jobs with dependencies. If a worker stops responding, its lease can expire; a fencing token keeps the old worker from overwriting its replacement’s result. Built with Django, PostgreSQL and RabbitMQ, with Helm charts for deployment.  
[Engine docs](https://abolfazlrwm.github.io/flowforge/)

**[MyGit](https://github.com/Abolfazlrwm/My-Git)** — A local version-control system written from scratch in C++17. Follow a commit from its SHA-256 objects through a diff and a three-way merge. It is a learning tool, not a replacement for Git.  
[Releases](https://github.com/Abolfazlrwm/My-Git/releases/latest)

## Skills in practice

| Area | Tools I use | Where to see them |
| --- | --- | --- |
| Full-stack | PHP, Laravel, Vue, TypeScript, Next.js, Django, HTMX | [Nobat](https://github.com/Abolfazlrwm/nobat) · [Football Battle Arena](https://github.com/Abolfazlrwm/football-battle-arena) · [GrowthPlanner](https://github.com/Abolfazlrwm/growthplanner) |
| ML & language | Python, NumPy, scikit-learn, FastAPI, Whisper, RAG, pgvector | [TinyGPT & RAG](https://github.com/Abolfazlrwm/Machine-Learning) · [Sokhan](https://github.com/Abolfazlrwm/sokhan) · [DocuBot](https://github.com/Abolfazlrwm/docubot) |
| Distributed systems | Go, gRPC, Redis, RabbitMQ, PostgreSQL | [FlowForge](https://github.com/Abolfazlrwm/flowforge) · [RateGate](https://github.com/Abolfazlrwm/rategate) |
| Delivery & operations | Docker Compose, GitHub Actions, Helm, Prometheus | [StackSmith](https://github.com/Abolfazlrwm/stacksmith) · [FlowForge](https://github.com/Abolfazlrwm/flowforge) |
| Systems programming | C++17, Qt, SQLite | [MyGit](https://github.com/Abolfazlrwm/My-Git) · [IUT Food](https://github.com/Abolfazlrwm/IUT_Food) · [Car Rental System](https://github.com/Abolfazlrwm/Car-Rental-System) |

## More projects

<details>
<summary>Browse the rest of my portfolio by topic</summary>

### Persian products & web apps

- [Nasim](https://github.com/Abolfazlrwm/Nasim) — Iranian city directory, local forecasts and offline Hafez poetry.
- [GrowthPlanner](https://github.com/Abolfazlrwm/growthplanner) — Bilingual daily planner with a Jalali calendar, built with Django and HTMX.
- [IUT Food](https://github.com/Abolfazlrwm/IUT_Food) — Campus food ordering with a Qt client, C++ server and offline SQLite storage.
- [Football Battle Arena](https://github.com/Abolfazlrwm/football-battle-arena) — Next.js match simulator: the same seed recreates the same match, down to the goal minute.
- [Tabah](https://github.com/Abolfazlrwm/tabah) — Chrome extension that measures active browsing time without sending history to a server.

### AI, evaluation & forecasting

- [PersianEval](https://github.com/Abolfazlrwm/persianeval) — Persian LLM benchmark for challenges such as half-spaces, informal language and idioms.
- [ForecastForge](https://github.com/Abolfazlrwm/forecastforge) — Time-series backtesting that keeps future data out of training; includes drift monitoring (beta).
- [NexusAgent](https://github.com/Abolfazlrwm/nexusagent) — Python agent runtime built on the standard library, with synchronous and asynchronous APIs.
- [NexusHub](https://github.com/Abolfazlrwm/NexusHub) — Alpha platform on NexusAgent: FastAPI gateway, API keys and step-by-step run traces.

### Infrastructure, networking & defensive security

- [StackSmith](https://github.com/Abolfazlrwm/stacksmith) — Deploys DocuBot on one VPS with blue-green releases, observability and backup restore drills.
- [RateGate](https://github.com/Abolfazlrwm/rategate) — Distributed rate limiting for Go services with Redis, REST and gRPC.
- [SecureSync](https://github.com/Abolfazlrwm/SecureSync) — Encrypted peer-to-peer file sync that transfers changed chunks rather than entire files.
- [NetScope](https://github.com/Abolfazlrwm/netscope) — Network diagnostics that distinguish a measured failure from a missing measurement.
- [Live Attack Map](https://github.com/Abolfazlrwm/live-attack-map) — A dashboard for visualizing SSH honeypot observations, with an offline demo mode.
- [Security](https://github.com/Abolfazlrwm/Security) — Python and Go utilities for authorized security reviews and audit reporting.

### Developer tools & computer science

- [Devloom](https://github.com/Abolfazlrwm/Devloom) — Read-only workspace checks for VS Code and CI; suggests fixes without executing them.
- [hyperfinder](https://github.com/Abolfazlrwm/hyperfinder) — Parallel C++17 file search with a fixed worker pool and cycle detection for symbolic links.
- [Car Rental System](https://github.com/Abolfazlrwm/Car-Rental-System) — A C++17 rental desk built on hand-written trees, hash tables, heaps and linked lists.
- [Awesome Scripts](https://github.com/Abolfazlrwm/awesome-scripts) — A curated English/Persian catalog of Telegram bots, web tools and desktop utilities.

</details>

## Contact & links

- **Email:** [ranjbaran.ar85@gmail.com](mailto:ranjbaran.ar85@gmail.com)
- **Nasim maintainer email:** [abolfazlranjbaran.dev@gmail.com](mailto:abolfazlranjbaran.dev@gmail.com)
- **LinkedIn:** [Abolfazl Ranjbaran](https://www.linkedin.com/in/abolfazl-ranjbaran-8307b1353/) · **Telegram:** [@Abolfazl_rwm](https://t.me/Abolfazl_rwm)
- **GitHub:** [@Abolfazlrwm](https://github.com/Abolfazlrwm) · **Hugging Face:** [Abol0pati](https://huggingface.co/Abol0pati)
- **Project resources:** [ML portfolio docs](https://abolfazlrwm.github.io/Machine-Learning/) · [PersianEval leaderboard](https://abolfazlrwm.github.io/persianeval/) · [Nasim docs](https://abolfazlrwm.github.io/Nasim/)
