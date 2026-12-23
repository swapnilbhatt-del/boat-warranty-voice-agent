# Iterations

| When (23 Dec) | What failed or changed | Fix |
|---|---|---|
| 10:39 | No failure. 27 API checks matched the case, including the 4.8 s slow record. | None needed |
| 10:45 | `prompt.md` and `PROMPT.md` are the same file on macOS, so the agent prompt overwrote the build brief and was left out of the first commits. | Brief restored from the session log. Agent prompt moved to `agent/prompt.md` |
