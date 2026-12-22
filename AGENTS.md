# Repository instructions

Thesisound turns sources into evidence-grounded Persian podcast lessons. The product name users see is «مقال».

## Commands

- Setup: `uv sync --extra dev --extra web-ui --extra gemini`. The test suite imports the web and Gemini packages, so `--extra dev` alone is not enough.
- Lint: `uv run ruff check .`
- Tests: `uv run python -m pytest tests/test_<area>.py`. Run the tests for what you changed, then the full suite once at the end. For a migration or a bug that is hard to reproduce, check as much as you need to.
- Web app: `uv run thesisound-web`

## Things the code does not show

- `thesisound eval` without `--dry-run`, tests marked `live`, and pipeline commands such as `analyze-source`, `concept-map`, `search-web` and `prepare-*` call paid model APIs. Ask before running them.
- A published `prompts/<id>/<version>/` directory is immutable, because old runs record its version and must stay reproducible. Change a prompt by adding a new version; the loader picks the highest one, so a new directory goes live immediately. Update the list in `prompts/README.md` with it.
- Prompts stay topic-neutral. Vocabulary from the owner's course (`research/`) is project data and does not belong in a prompt.
- Persian text shown to users follows `docs/05-ui-redesign/03-product-language.md`. UI changes follow `DESIGN.md` and `PRODUCT.md`.
- `workspaces/` and `artifacts/` hold real project runs that are not in git, so deleting them cannot be undone.
- `docs/ui-refactor/` is design-tool output; do not edit it by hand.

## Scope

Do what was asked. If you notice other work worth doing, list it at the end and leave it alone.

## Skills

Shared skills live in `.agents/skills/<name>/SKILL.md`. Claude Code does not discover that folder by itself, so read the file when the task matches:

- `impeccable`: designing, reviewing or polishing the web UI.
- `humanizer`: editing prose that sounds AI-written.
- `plain-english`: explaining work to the user without jargon.
