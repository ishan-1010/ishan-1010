<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Ishan Katoch, Senior AI Engineer. An animated diagram shows one request moving through retrieval, an LLM, tools and evaluation." src="assets/header-light.svg" width="100%">
</picture>

I build LLM products in Python, mostly agents, retrieval and evaluation, and the backends that keep them reliable. When a library I depend on breaks, I try to fix it upstream.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ishan--katoch-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ishan-katoch)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--1013--2661-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0004-1013-2661)
[![Medium](https://img.shields.io/badge/Medium-ikatoch72-000000?style=flat-square&logo=medium&logoColor=white)](https://medium.com/@ikatoch72)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="13 merged pull requests across 7 projects in 2026. Transformers tokenizer fix from 7.3 seconds to 0.5 milliseconds. Sole-author ROCLING 2026 paper in the ACL Anthology. 5 talks at CNCF, GDG and IEEE events." src="assets/stats-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="Python, PyTorch, FastAPI, Flask, Redis, PostgreSQL, Google Cloud, Azure, AWS, Docker, Kubernetes, GitHub Actions" src="assets/stack-light.svg" height="40">
</picture>

### Open source

13 merged pull requests across 7 projects in 2026, mostly bug fixes with regression tests.

| Project | What I worked on | Pull requests |
| :-- | :-- | :-- |
| [Hugging Face Transformers](https://github.com/huggingface/transformers) | Tokenizer slowdowns after the v5 refactor, where one 5,000-token case went from 7.3 s to 0.5 ms[^bench], and a stale cache that broke encode and decode round trips | [#46323](https://github.com/huggingface/transformers/pull/46323) [#46535](https://github.com/huggingface/transformers/pull/46535) [#47425](https://github.com/huggingface/transformers/pull/47425) [#47557](https://github.com/huggingface/transformers/pull/47557) [#47440](https://github.com/huggingface/transformers/pull/47440) |
| [Celery / Kombu](https://github.com/celery/kombu) | Messages lost on AWS SQS at worker shutdown, the reconnect bug that fix exposed, and a Redis test that closed a 2015 issue | [#2648](https://github.com/celery/kombu/pull/2648) [#2782](https://github.com/celery/kombu/pull/2782) [#2695](https://github.com/celery/kombu/pull/2695) |
| [aiohttp](https://github.com/aio-libs/aiohttp) | A crash when reusing connections with `keepalive_timeout=None`, backported to 3.14 and 3.15 | [#13757](https://github.com/aio-libs/aiohttp/pull/13757) |
| [OpenTelemetry GenAI](https://github.com/open-telemetry/opentelemetry-python-genai) | Trace context leaking out of smolagents streams | [#1006](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1006) |
| [Pydantic Settings](https://github.com/pydantic/pydantic-settings) | `AliasPath` settings that failed to parse | [#980](https://github.com/pydantic/pydantic-settings/pull/980) |
| [Hugging Face PEFT](https://github.com/huggingface/peft) | Test coverage for the RandLoRA tuner | [#3513](https://github.com/huggingface/peft/pull/3513) |
| [A2A JS SDK](https://github.com/a2aproject/a2a-js) | Proto3 JSON conformance tests against the Python SDK | [#644](https://github.com/a2aproject/a2a-js/pull/644) |

> [!NOTE]
> In review: fixes for Google ADK, LiteLLM and Transformers.

<details>
<summary>Code reviews and bug reports</summary>
<br>

- Reproduced and measured a Redis busy-loop fix in Kombu before it merged ([#2776](https://github.com/celery/kombu/pull/2776)).
- Reviewed an SQS reject fix in Kombu at the maintainer's request and found a cache that was never refreshed ([#2784](https://github.com/celery/kombu/pull/2784)).
- Reported a streaming telemetry bug in Google ADK that recorded one answer as 137 messages. The ADK team reworked it for every non-Gemini model ([#7815](https://github.com/google/adk-python/pull/7815)).
- Co-author credit on a chat-template fix in sentence-transformers ([#3902](https://github.com/huggingface/sentence-transformers/pull/3902)).

</details>

### Research

- **Structure Over Semantics: A Controlled Re-Evaluation of Multi-Party Conversation Disentanglement.** ROCLING 2026, sole author. [Paper](https://aclanthology.org/2026.rocling-main.36/) | [Code](https://github.com/ishan-1010/structure-over-semantics)
- **Reproducing and Extending ReAct with Open-Source Local Language Models.** Preprint, 2026. [Zenodo](https://zenodo.org/records/19508009)
- **Evaluation of Student Engagement Using Deep Learning in E-Learning Environment.** ICDSAAI 2023, first author. [IEEE Xplore](https://ieeexplore.ieee.org/document/10452535)

### Talks and workshops

| When | Where | Topic | Material |
| :-- | :-- | :-- | :-- |
| Dec 2026 | MeghManthan, GDG Cloud New Delhi | Building interfaces with Gemini and A2UI | [Codelab](https://github.com/ishan-1010/a2ui-codelab) |
| Nov 2026 | DevFest Jalandhar | Chrome DevTools for broken or slow websites | [Demo](https://github.com/ishan-1010/devfest-devtools-demo) |
| Oct 2026 | CNCF Chandigarh | Why an observability bill can outgrow the cluster bill | |
| Apr 2026 | Build with AI, GDG Cloud New Delhi | Vector search with AlloyDB Omni on GKE | [Workshop kit](https://github.com/ishan-1010/AlloyDB-Omni-EmbeddingGemma-on-GKE) |
| Feb 2026 | IEEE IGDTUW | A self-correcting Gemini agent | [Notebook](https://github.com/ishan-1010/IEEE-IGDTUW-Workshop-Agentic) |

### Projects

- [Prahari](https://github.com/ishan-1010/Prahari): reads work permits and sensor data together to catch industrial-safety risks no single alarm flags, and routes every action through human approval.
- [Agent Injection Suite](https://github.com/ishan-1010/agent-injection-suite): offline tests that score how well an AI agent resists prompt injection and tool misuse.
- [Token Atlas](https://token-atlas-nu.vercel.app): compares 10 LLM tokenizers across 28 languages, in the browser.

[^bench]: Measured locally on the reproduction from the original issue.
