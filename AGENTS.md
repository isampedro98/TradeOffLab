# TradeOffLab engineering guidelines

## Product constraints
- Treat the application as a structured decision workspace, not a generic chatbot or an autonomous agent platform.
- Keep one decision engine and shared persistence/provider interfaces. Validate domain-specific templates starting with Technology Lab before building more labs.
- The LLM proposes, interprets, and critiques; deterministic code validates and computes scores. Separate measured evidence, assumptions, and subjective judgments.
- Do not introduce a graph database, vector store, or new infrastructure without a measurable requirement. Prototype graph semantics with existing data structures first.

## Workflow
- Work on a named feature/fix/chore branch and open a pull request; do not push directly to main.
- Link the relevant GitHub issue and specify acceptance criteria. Preserve existing public API/export compatibility unless a migration is explicitly planned.
- Run the checks documented in docs/QUALITY.md; add tests for changed behavior. Keep routine CI independent of model credentials and external web research.
- Do not commit secrets, live provider keys, or private source material. Do not publish or bump a release version without the owner's approval.
- Record actual test/benchmark results, unknowns and limitations. Never claim a performance or decision-quality improvement without measurements.
- Keep README, docs/ROADMAP.md and docs/CHANGELOG.md aligned with implemented behavior, not merely plans.
