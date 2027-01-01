# TradeOffLab

TradeOffLab is an open-source AI-assisted decision engineering workspace.

It is not a chatbot. It is a structured system for building, reviewing, critiquing, and exporting important decisions with traceable reasoning.

The product is designed for decisions such as:

- ERP adoption
- cloud provider selection
- architecture choices
- buy vs build analysis
- procurement automation
- software stack decisions
- strategic technical tradeoffs

## Product Identity

TradeOffLab should feel closer to:

- engineering workflows
- architecture decision records
- analytical workspaces
- structured review systems

It should not feel like:

- a generic chat app
- an agent hype platform
- a SaaS-first collaboration product
- an autonomous multi-agent system

The value proposition is simple:

AI-assisted decision engineering with traceable and criticizable reasoning.

## Example: Water renewability decision

A real dossier produced in the workspace — not a chat summary. The question: *Can water be considered a renewable resource from the perspective of current civilization?*

![Adversarial review in the TradeOffLab workspace](docs/assets/water-adversarial-review.png)

The pipeline moves from explicit options and weighted criteria through assumptions, evidence, a scored tradeoff matrix, adversarial critique, and a conditional recommendation. Exports are Markdown and JSON.

| Stage | What you get |
|-------|----------------|
| Frame | Question, context, success criteria |
| Analysis | Options, weighted criteria, assumptions (confidence + impact-if-false), evidence |
| Synthesis | Tradeoff matrix and recommendation memo with conditions |
| Critique | Adversarial review with severity, consequences, and mitigation tests |

One finding from the adversarial review (2-option iteration — the review pushed back on the frame itself):

> **Binary options preclude nuanced conditional classification** (medium)  
> The brief asks whether a binary classification is adequate, but the options are strictly yes/no. The analysis is forced into an oversimplified answer.  
> *Mitigation:* add a third option such as “conditionally renewable under X, Y, Z.”

After adding that third option, the dossier shifted to a **conditional** recommendation with lower overall risk. That iteration story is documented in the example folder.

| | 2 options | 3 options (+ “it depends”) |
|--|-----------|----------------------------|
| Adversarial risk | High | Medium |
| Recommendation | Not renewable | Conditionally renewable |
| Key critique | Option set prevents the answer you want | Energy weighting still too low |

**Full exports:** [`examples/water-renewability/dossier.md`](examples/water-renewability/dossier.md) · [`dossier.json`](examples/water-renewability/dossier.json) · [example README](examples/water-renewability/README.md)

## Core Principles

Every important recommendation should be:

- structured
- editable
- traceable
- criticizable
- reproducible
- exportable

The architecture prioritizes:

- local-first workflows
- reproducibility
- provider-agnostic AI
- maintainability
- structured outputs
- modularity
- explainability
- observability
- clean domain-driven naming

## MVP Scope

The initial MVP must support:

1. Create a decision
2. Capture a structured decision frame (title, brief, question, context — manual today; no dedicated frame generator yet)
3. Define and edit options
4. Define and edit weighted criteria
5. Generate assumptions
6. Generate tradeoff analysis
7. Generate adversarial review
8. Generate a conditional recommendation
9. Export markdown and JSON
10. Persist data locally

The MVP explicitly excludes:

- authentication
- payments
- multi-user support
- advanced RAG
- vector databases
- autonomous agents
- enterprise infrastructure
- Kubernetes
- scraping systems

## Domain Model

TradeOffLab uses strong domain-driven naming. The initial domain entities are:

- `Decision`
- `Option`
- `Criterion`
- `Assumption`
- `Evidence`
- `Claim`
- `TradeoffMatrix`
- `AdversarialReview`
- `RecommendationMemo`
- `DecisionTrace`

Example fields:

```text
Decision
- id
- title
- decision_brief
- question
- context
- created_at
- updated_at

Criterion
- id
- decision_id
- name
- description
- weight
- measurement_type

Assumption
- id
- statement
- confidence
- impact_if_false
- validation_method

RecommendationMemo
- recommended_option
- rationale
- confidence
- conditions
- fallback_option
```

## AI Architecture

TradeOffLab should use deterministic AI pipelines with structured outputs, not autonomous agents. Bounded role-based orchestration is acceptable when it remains finite, inspectable, and tied to explicit workspace actions.

Target orchestration (steps are independent endpoints today; no single `runDecisionAnalysis()` yet):

```text
runDecisionAnalysis()            # not implemented as one call yet
|- captureDecisionFrame()        # manual CRUD today
|- defineOptions()               # manual CRUD today
|- defineCriteria()              # manual CRUD today
|- generateAssumptions()         # implemented
|- generateEvidence()            # implemented with bounded web research
|- generateTradeoffMatrix()      # implemented
|- generateAdversarialReview()   # implemented
'- generateRecommendationMemo()  # implemented
```

Each generation step must:

- receive structured inputs
- produce structured outputs
- validate outputs against schemas
- persist outputs
- support independent regeneration

Free-form parsing is out of scope. AI outputs must validate against explicit schemas.

## Technology Direction

Frontend:

- Next.js
- TypeScript
- Tailwind (custom workspace components; shadcn/ui is planned, not wired yet)

Backend:

- FastAPI
- Python
- Pydantic

Persistence:

- PostgreSQL

AI Layer:

- LiteLLM
- Gemini Flash as default MVP model
- Qwen via Ollama as optional local model path
- strict structured JSON outputs

Infrastructure:

- Docker Compose
- local-first development
- `.env` configuration

## Provider Strategy

The system must remain provider-agnostic.

```text
TradeOffLab
  -> LiteLLM
     -> Gemini / OpenAI / Anthropic / Ollama
```

Gemini Flash is the default MVP provider because it offers:

- strong structured-output support
- large context windows
- low latency
- a practical free-tier starting point

Reliability requirements (partially implemented):

- schema-driven prompting — done
- JSON-mode or equivalent structured generation — done
- validation after every generation — done
- retry or repair flow on validation failure — not implemented yet

Reference material:

- `https://docs.litellm.ai/docs/completion/json_mode`
- `https://ai.google.dev/gemini-api/docs/structured-output`

## Suggested Repository Structure

```text
tradeofflab/
|- apps/
|  |- web/
|  '- api/
|- packages/
|  |- schemas/
|  |- prompts/
|  |- core/
|  '- ui/
|- examples/
|  |- water-renewability/
|  |- erp-adoption/
|  '- database-platform-choice/
|- docs/
|- docker/
|- .devcontainer/
'- docker-compose.yml
```

## UI Direction

The product should resemble a decision lab or engineering review workspace.

Suggested navigation:

- Overview
- Options
- Criteria
- Assumptions
- Evidence
- Tradeoffs
- Adversarial Review
- Recommendation
- Export

Suggested layout:

- left sidebar for decision sections
- central structured editing workspace
- right panel for decision trace, AI warnings, assumptions, and provenance

The UI should not center the product around chat. The primary interaction model is structured editing and review.

## First Build Targets

The first implementation cycle should deliver:

1. Monorepo scaffold
2. Docker Compose setup
3. Next.js frontend
4. FastAPI backend
5. LiteLLM integration
6. Gemini Flash default provider configuration
7. Shared schemas package — reserved, not populated
8. `Decision` entity and persistence — done
9. Structured AI generation pipeline — done for assumptions through recommendation memo
10. One end-to-end example — bootstrap seed uses `PostgreSQL vs MySQL vs SQL Server`; `examples/erp-adoption` is a separate fixture

## Local-First Setup Goal

The baseline developer experience should be:

```bash
git clone <repo>
cp .env.example .env
docker compose up
```

A new contributor should be able to run the project locally without cloud infrastructure or platform-specific orchestration.

## Repository Layout

The repository includes a runnable local MVP:

- `apps/web`: Next.js decision workspace (sections, CRUD, generation triggers, export)
- `apps/api`: FastAPI service with normalized persistence and LiteLLM-backed generation
- `packages/*`: reserved boundaries for schemas, prompts, core logic, and shared UI (placeholders today)
- `examples/`: curated dossiers and JSON fixtures (see `examples/water-renewability/` for a full walkthrough)
- `docs/assets/`: screenshots and other documentation media
- `docker-compose.yml`: local `web` + `api` + `postgres` + `litellm`
- `docker-compose.lite.yml`: optional lightweight LiteLLM image override
- `apps/api/alembic/`: schema migrations (run automatically on API startup)
- `.env.example`: baseline environment variables

## API Tests

From the repo root (uses the API container):

```bash
docker compose run --rm --no-deps api sh -lc "pip install -q -r requirements-dev.txt && pytest -q"
```

Contract tests mock LiteLLM HTTP responses and stub generation services with in-memory SQLite.

## Getting Started

1. Copy `.env.example` to `.env`
2. Set `GEMINI_API_KEY` if you want the Gemini path
3. Run `docker compose up --build`
4. Open `http://localhost:3000`
5. Check the API at `http://localhost:8000/api/v1/health`
6. Check the LiteLLM proxy at `http://localhost:4000`

For a local Qwen path through Ollama:

1. Run `docker compose --profile local-llm up --build`
2. Pull the model once with `docker compose exec ollama ollama pull qwen3:8b`
3. Set `LITELLM_MODEL=tradeofflab-qwen-local`
4. Set `LITELLM_RESPONSE_FORMAT_STRATEGY=json_object`

GPU options for Ollama:

1. Native host Ollama on Windows is the simplest GPU path. According to the official Ollama Windows docs, native Windows supports NVIDIA and AMD Radeon GPUs. In that setup:
   `OLLAMA_BASE_URL=http://host.docker.internal:11434`
   Run Ollama on the host and keep `litellm`/`api` in Docker.
2. Dockerized Ollama with NVIDIA GPU is supported on Linux and on Windows with WSL2, but requires the NVIDIA Container Toolkit. Start it with:
   `docker compose -f docker-compose.yml -f docker-compose.ollama-gpu.yml --profile local-llm up --build`
3. For AMD in Docker, Ollama documents a separate Linux-oriented path using ROCm or Vulkan. This repo does not enable that automatically; the recommended Windows path for AMD is native Ollama on the host.

The default stack uses the official stable LiteLLM image:

```bash
docker compose up --build
```

For a lighter local stack, use the compose override:

```bash
docker compose -f docker-compose.yml -f docker-compose.lite.yml up --build
```

The lite override keeps the same topology but replaces the official stable
LiteLLM image with a local slim build.

Useful API paths in the current build:

- `GET /api/v1/health`
- `GET|POST /api/v1/decisions`
- `GET|PATCH|DELETE /api/v1/decisions/{decision_id}`
- `POST /api/v1/decisions/seed/bootstrap-example`
- `GET /api/v1/decisions/{decision_id}/export/json`
- `GET /api/v1/decisions/{decision_id}/export/markdown`
- Nested CRUD: `.../options`, `.../criteria`, `.../assumptions`, `.../evidence`
- Generation: `POST .../criteria/generate`, `.../evidence/generate`, `.../assumptions/generate`, `.../tradeoff-matrix/generate`, `.../adversarial-review/generate`, `.../recommendation-memo/generate`
- Artifacts: `GET .../tradeoff-matrix`, `.../adversarial-review`, `.../recommendation-memo`

See `docs/ARCHITECTURE.md` and `docs/AUDIT.md` for module boundaries and gap analysis, and [QUALITY.md](docs/QUALITY.md) for provider-independent CI and local checks.

Variables that matter for the current local stack:

- `DATABASE_URL`: must point to `db:5432` because the API container reaches Postgres through the Compose service name
- `LITELLM_BASE_URL`: must point to `http://litellm:4000` because the API container reaches LiteLLM through the Compose service name
- `LITELLM_MODEL`: defaults to the local proxy alias `tradeofflab-default`
- `LITELLM_MASTER_KEY`: secures the local LiteLLM proxy
- `LITELLM_API_KEY`: the credential the backend will use when calling LiteLLM
- `GEMINI_API_KEY`: the upstream provider key LiteLLM uses to reach Gemini
- `OLLAMA_BASE_URL`: where LiteLLM can reach Ollama when using the local Qwen path
- `OLLAMA_LITELLM_MODEL`: LiteLLM model string for the local Ollama target
- `OLLAMA_IMAGE`: container image for the local Ollama service; defaults to `ollama/ollama:latest`
- `LITELLM_RESPONSE_FORMAT_STRATEGY`: use `json_schema` for Gemini and `json_object` for local Ollama/Qwen
- `WEB_RESEARCH_SEARCH_PROVIDER`: search backend used by evidence research; defaults to `duckduckgo_html`

Current implementation status:

- Workspace UI covers Overview, Options, Criteria, Assumptions, Evidence, Tradeoffs, Adversarial Review, Recommendation, and Export
- Postgres persistence for all core MVP entities except `Claim` and `DecisionTrace`
- Schema-validated AI generation for criteria, evidence, assumptions, tradeoff matrix, adversarial review, and recommendation memo
- Markdown and JSON dossier export
- LiteLLM proxy with Gemini as the default upstream provider and optional Ollama/Qwen local routing
- Evidence generation upgraded from source leads to bounded web research with persisted URLs, excerpts, and queries

Still open for Phase 1 completion:

- shared `packages/schemas` (types are duplicated between API and web today)
- generation provenance and `DecisionTrace`
- retry/repair on model validation failure
- broader test coverage and PostgreSQL integration/migration tests (CI baseline and offline CRUD/export checks are defined in `docs/QUALITY.md`)
- right-side trace panel described in UI direction below

## Current Status

Phase 1 (core decision workspace MVP) is in progress and largely functional locally. The main remaining work is traceability hardening, shared contracts, and quality gates—not greenfield CRUD.

See:

- `docs/AUDIT.md` — repository audit and MVP checklist
- `docs/ARCHITECTURE.md` — module boundaries
- `docs/CHANGELOG.md`
- `docs/DEVELOPMENT_DECISIONS.md`
- `docs/TODOs.md`
- `docs/ROADMAP.md`
- `docs/WHY_THIS_REPO_EXISTS.md`

## License

This repository is distributed under the license in `LICENSE`.
