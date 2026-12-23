# Decisions

- **AI help:** the build brief was drafted with Claude in a separate planning chat. Claude Code did the build under my direction.
- **Soft errors header:** the case JSON leaves `headers` empty. I add `X-Mesa-Soft-Errors: 1` to every tool, so errors come back as HTTP 200 with `error`, `message` and `status`, and the language model can read them. Checked with curl on the live API.
- **Content type:** both POST tools send `Content-Type: application/json`.
- **Empty order_id:** `raise_ticket` accepts an empty string and returns a ticket. Checked with curl.
- **No GPT-4.1 mini:** Bolna's changelog says it stops working on 31 December 2026.
- **No Telegram or notify step:** the exam team confirmed it is not needed.
- **Transfer number:** a real test phone stands in for the human desk. It is set only in Bolna and written here as +91XXXXXXXXXX.
- **Business case inputs:** boAt's call volume is not public. I use 1%, 2% and 4% of FY25 units a year as labelled estimates.
- **Call page:** a plain student page with no boAt logo, so nobody mistakes it for an official site.
