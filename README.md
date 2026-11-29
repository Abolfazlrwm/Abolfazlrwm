# Hi, I'm Abolfazl Ranjbaran 👋

**Machine Learning engineer** — I build ML the way production teams do:
structured codebases, tests that run in CI, evaluation numbers you can re-run,
and releases you can audit.

- 🔭 **Main work:** [Machine-Learning](https://github.com/Abolfazlrwm/Machine-Learning) — a production-shaped ML portfolio (v2.12.0, 20 tagged releases)
- 🌐 **Portfolio site:** [abolfazlrwm-ml-portfolio.vercel.app](https://abolfazlrwm-ml-portfolio.vercel.app)
- 📚 **Documentation:** [abolfazlrwm.github.io/Machine-Learning](https://abolfazlrwm.github.io/Machine-Learning/)
- 🤖 **Live demos:** [Persian RAG assistant](https://huggingface.co/spaces/Abol0pati/farsi-rag-assistant) · [GPT from scratch in your browser](https://huggingface.co/spaces/Abol0pati/tiny-gpt-fa)
- 📫 **Contact:** ranjbaran.ar85@gmail.com

---

## Featured work — `Machine-Learning`

| Project | What makes it interesting | Headline number |
|---|---|---|
| **Persian RAG assistant** | E5 + FAISS fused with a from-scratch BM25 via RRF; bilingual query expansion, injection guardrails, semantic cache, SSE streaming | Hybrid **Hit@1 = 0.967** · re-rank lifts Hit@1 **0.81 → 0.92** |
| **TinyGPT** | Reverse-mode autograd engine + transformer + Adam in **raw NumPy** — no PyTorch; runs in-browser via WASM | **249k params**, 65 s CPU training, grad-check ~1e-10 |
| **AI-text detector** | TF-IDF + stylometric features (SVM vs NB vs LR) | ROC-AUC **0.964** |
| **Stock movement ML** | Walk-forward, leakage-free backtest with costs | **+25.45%** / 696 OOS days — and an honest **ROC-AUC 0.53**, published on purpose |
| **Recommender / SMS spam** | CF + ALS from scratch · TF-IDF + GridSearchCV baseline | RMSE **0.875** · Accuracy **0.975** |
| **Serving layer** | One FastAPI contract over all families: OpenAPI, SSE, per-stage Prometheus metrics | 320+ tests in CI, 93% measured coverage |

**Engineering decisions are written down:** [11 ADRs](https://abolfazlrwm.github.io/Machine-Learning/adr/) — why RRF, why a contract test pins the embedding dimensions (a real 768-vs-384 drift incident), why CI runs network-free, why the unflattering numbers stay published.

![GitHub stats](https://github-readme-stats.vercel.app/api?username=Abolfazlrwm&show_icons=true&hide_border=true&bg_color=1a1b26&title_color=7aa2f7&icon_color=ffd21e&text_color=e6e8ef)

## Stack

![Python](https://img.shields.io/badge/Python-3.12-3776ab?style=flat&labelColor=1a1b26)
![NumPy](https://img.shields.io/badge/NumPy-core-4dabcf?style=flat&labelColor=1a1b26)
![scikit-learn](https://img.shields.io/badge/scikit-learn-ff8c00?style=flat&labelColor=1a1b26)
![FAISS](https://img.shields.io/badge/FAISS-retrieval-2e51a2?style=flat&labelColor=1a1b26)
![FastAPI](https://img.shields.io/badge/FastAPI-serving-009485?style=flat&labelColor=1a1b26)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-ff4b4b?style=flat&labelColor=1a1b26)
![Docker](https://img.shields.io/badge/Docker-deploy-2496ed?style=flat&labelColor=1a1b26)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-262a3b?style=flat&labelColor=1a1b26)

<!--
Fine print: every number above is reproducible from committed code and seeds —
see the repository's README and the Engineering Decision Records page.
-->
