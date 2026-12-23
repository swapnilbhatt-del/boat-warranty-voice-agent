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
- **Agent created by duplication:** I duplicated my practice agent to keep working telephony and engine defaults, then replaced its prompt, voice, tools and messages. The practice agent itself was not changed.
- **Language model: `gpt-6-luna`, not Gemma 4 26B.** Both are on Bolna's Value rate ($0.04 a minute), so cost did not decide it. In chat tests with nearly the same prompt, Gemma offered a pickup on Friday 25 December, a day the API never returned, and asked a needless question instead of checking the warranty on a wet headset. `gpt-6-luna` offered only real slots and called the tools in order. This was a small comparison of a few chats, not a benchmark. The prompt was also tightened during it.
- **Temperature:** `gpt-6-luna` accepts only temperature 1, so the prompt and tool results carry the control. Verbosity and reasoning effort are set to low.
- **Voice and speech:** Deepgram nova-3 with product keywords, and ElevenLabs Turbo v2.5 with an Indian English voice.
- **Engine:** endpointing 250 ms, linear delay 450 ms, silence hangup 20 s so a 4.8 s tool call never ends the call, call limit 7 minutes, noise cancellation 85.
- **Hangup prompt:** Bolna's default ends the call on "thank you". Mine needs a clear goodbye and no pending booking, ticket or transfer.
