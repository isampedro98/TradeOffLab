# Quality baseline

This document defines the initial, provider-independent quality gate for the active MVP (issue #2). CI is a baseline, not an assertion that the decision engine is correct or that its outputs are better than a standalone LLM.

## Continuous integration

The GitHub Actions workflow `Validate TradeOffLab` checks pull requests to `main` and pushes to `main`:

- API: Python 3.12, requirements-dev.txt, compile check, pytest.
- Web: Node 20 (matching the existing Dockerfile), npm ci, lint, TypeScript check and production build.
- The API suite uses SQLite and stubbed providers, with no Gemini key or Ollama server. The frontend build may fetch the existing Google Fonts assets; dependency installation requires network access.

## Reproduce locally

From `apps/api` in a Python 3.12 virtual environment:

```sh
python -m pip install -r requirements-dev.txt
python -m compileall -q app tests
python -m pytest -q
```

From `apps/web` with the Node version matching the Dockerfile:

```sh
npm ci --no-audit --no-fund
npm run lint
npx --no-install tsc --noEmit
npm run build
```

Never commit a real provider API key. The local-model acceptance exercise in issue #3 is separate from CI: test live Ollama on the owner's machine, with recorded model tag and hardware.

## Scope and limitations

- HTTP contract tests cover decision CRUD, bootstrap idempotence, dossier JSON/Markdown, and missing decisions.
- Matrix regression tests cover a complete grid, missing pairs, and duplicate pairs.
- SQLite does not validate PostgreSQL-specific DDL or migration behavior; add PostgreSQL integration and migration tests separately.
- Frontend lint/typecheck/build are not browser interaction tests.
- Dependency auditing, full coverage, live LLM evaluation and graph experiments remain separate backlog work.
