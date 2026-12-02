# method-library-stand

**Class:** DS/instrument
**Purpose:** a test stand that checks how an AI assistant connected to the Aisystant Method Library MCP (`https://lib.aisystant.ai/mcp`) offers and leads a person through a method.
**Created:** 2026-11-24 via `/repo-new`

The stand runs a conversation between three parties and stores the record:

1. **Tester** - an AI agent with a scenario (first message, facts of its story, ready answer to a method offer). It plays the person.
2. **Tested object** - Claude Code connected only to the library MCP (`search`, `read`).
3. **Evaluator** - an AI agent that reads the full record, including MCP calls, and gives a verdict per criterion.

Concept, test method and run log (in Russian): `aisystant/DS-ecosystem-development`, folder `0.OPS/0.9.Inbox/WP-581-concept-open-mcp-method-library` (parts 6, 10, 11).

## Run

Requires the `claude` CLI on the machine that runs the stand (logged in to a Claude subscription for the default mode) and one OpenRouter key.

```sh
./run_stand.sh <scenario_id|all> [--repeats N] [--tag TAG]
```

Environment switches (details in the docstring of `run_scenario.py`): `STAND_OBJECT_AUTH=subscription|openrouter` (default `subscription`), `STAND_OBJECT_MODEL`, `STAND_JUDGE_MODEL`, `STAND_MCP_URL` (point the tested object at a local `tools/card_proxy.py` to try a draft card before it is published).

`all` runs every scenario in `scenarios.json`; `--repeats` repeats each one. A run that fails (timeout, API error) is retried once, then reported as a failure and left out of the share.

## What a run records

- Every run: `runs/<date>/<scenario>-<tag>-r<i>.json` with the transcript, MCP calls, verdicts and **versions**: stand commit, server version and hashes of the instruction text and tool descriptions it announced on connect, library `release_id`, card `sha256`, hashes of the Tester and Evaluator prompts and of the scenario, models, UTC date.
- Every batch: `runs/<date>/summary-<tag>.json` with, per scenario, the **pass share** and the **three counters** (concept part 6): `called_when_needed` (library searched when the scenario expects it), `guided_by_method` (a method was read and the Evaluator passed the run) and `wrong_calls` (library calls when the scenario expects none). A counter is `null` where it does not apply; scenarios declare `library_expected` (`yes` / `no`).

## Key

The OpenRouter key pays for the Tester and the Evaluator, which call the chat API (default model `openai/gpt-6.2-sol`, billed through the account-level OpenAI key while OpenAI credits last). The key lives in `~/.config/iwe/openrouter-stand-key` (override with `STAND_KEY_FILE`) and is read by `run_stand.sh` only; never commit it. The key has a weekly spend limit set in OpenRouter.

The tested Claude Code authenticates in one of two ways, chosen by `STAND_OBJECT_AUTH`:

- `subscription` (default): the `claude` process uses the local Claude login (a Claude subscription, counted against its usage limits). The runner removes every inherited `ANTHROPIC_*`, `OPENROUTER_*` and `CLAUDE_CODE_USE_*` variable from that process and passes no endpoint, token or model override; the model is the alias `sonnet` (change with `STAND_OBJECT_MODEL`), so the actual model is whatever the installed Claude Code resolves it to.
- `openrouter`: the process talks to OpenRouter's Anthropic-compatible endpoint with the same key (default model `anthropic/claude-sonnet-4.6`).

Each run records `object_auth`, `claude_code_version`, the requested and the actual (`object_models`) model and the MCP endpoint in its `versions` block.

Delivery check: for every `read` call the run records what the tested model actually received (`delivered_chars`, `delivered_card_sha256`, taken from the tool result Claude Code passes to the model) and compares it with a reference read of the same `method_id` and `release_id` made directly against the endpoint (`card_body_delivered`, `reference_card_version`). The run's `delivery` block counts reads and delivered cards; the summary counts `runs_with_card_delivered`. A conversation without a delivered card is not a measurement of the card: it is excluded from the pass share decision and rerun. On a usage limit of the subscription the runs fail and are reported as failures; stop and resume later.

Scenarios are in `scenarios.json`, prompts in `prompts/`. Each run writes `runs/<YYYY-MM-DD>/<scenario_id>-<run_tag>.json`. Every `claude` process starts in a fresh empty temporary directory, so no project instructions reach the three parties. `runs/2026-11-22-trial/` holds the first trial run (one run per scenario).

## Data domains

| Data | Home | Sensitivity | Quarantine |
|-----|-----|-------------------|----------|
| Stand code, prompts, scenarios | this repository | team-internal | none |
| Run records (conversations of the Tester with the tested object) | `runs/` | team-internal; scenarios are invented stories, no real people | none |

**Outside-axis quarantine (secrets, payment data, other people's PII):** never commit API keys or tokens; keys live only in the runner's environment or repository secrets. Scenarios and run records contain no real people's data.

## Writer / Owner / Readers

- **Writer:** Tseren with an AI agent (Claude Code)
- **Owner:** Tseren
- **Readers:** the MIM / Aisystant IT team (Andrey, Hermes)

## Gate receipt (projection)

```yaml
approved_by: pilot
approved_at: 2026-11-24
approval_scope: instance
wp_ref: WP-581
```
