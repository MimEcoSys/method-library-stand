# Pre-merge trials through a local proxy (2026-11-29)

All three trials run scenario S1-cloud-needed three times through `tools/card_proxy.py`,
which forwards everything to https://lib.aisystant.ai/mcp (server 1.1.0, release b6535c8c)
and changes only the `read` result.

| Folder | Card | Card Markdown in structuredContent | Result |
|---|---|---|---|
| `no-markdown-card020` | 0.2.0 draft | no (as the live server) | 0/3; the model saw only metadata and led from memory |
| `markdown-card010` | 0.1.0 (live) | yes | 0/3; follows the card order, stops at the 15-reply limit |
| `markdown-card020` | 0.2.0 draft | yes | 0/3; follows the card order, stops at the 15-reply limit earlier |

Finding: Claude Code shows the model only `structuredContent` when a tool result has it;
the live `read` puts the card Markdown only in `content`, so the card never reached the model
in runs 1-3. `cards-draft/MIM.M.015/METHOD.md` holds the 0.3.0 draft (not yet trialled).
