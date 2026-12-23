# Decisions

- **AI help:** the build brief was drafted with Claude in a separate planning chat. Claude Code did the build under my direction.
- **Soft errors header:** the case JSON leaves `headers` empty. I add `X-Mesa-Soft-Errors: 1` to every tool, so errors come back as HTTP 200 with `error`, `message` and `status`, and the language model can read them. Checked with curl on the live API.
- **Content type:** both POST tools send `Content-Type: application/json`.
- **Empty order_id:** `raise_ticket` accepts an empty string and returns a ticket. Checked with curl.
- **No GPT-4.1 mini:** Bolna's changelog says it stops working on 31 December 2026.
- **No Telegram or notify step:** the exam team confirmed it is not needed.
- **No live transfer:** the case PDF asks for Transfer Call after the ticket. The requirement was later changed to ending the call, so I removed the Transfer Call tool and its number. The agent raises the ticket, reads the number twice, gives the callback time from the ticket and ends the call. If no ticket could be raised, it says that no callback is arranged.
- **Business case inputs:** boAt's call volume is not public. I use 1%, 2% and 4% of FY25 units a year as labelled estimates.
- **Call page:** a plain student page with no boAt logo, so nobody mistakes it for an official site.
- **Agent created by duplication:** I duplicated my practice agent to keep working telephony and engine defaults, then replaced its prompt, voice, tools and messages. The practice agent itself was not changed.
- **Language model: `gpt-6-luna`, not Gemma 4 26B.** Both are on Bolna's Value rate ($0.04 a minute), so cost did not decide it. In chat tests with nearly the same prompt, Gemma offered a pickup on Friday 25 December, a day the API never returned, and asked a needless question instead of checking the warranty on a wet headset. `gpt-6-luna` offered only real slots and called the tools in order. This was a small comparison of a few chats, not a benchmark. The prompt was also tightened during it.
- **Temperature:** `gpt-6-luna` accepts only temperature 1, so the prompt and tool results carry the control. Verbosity and reasoning effort are set to low.
- **Voice and speech:** Deepgram nova-3 with product keywords, and ElevenLabs Turbo v2.5 with an Indian English voice.
- **Engine:** endpointing 700 ms (raised from 250 ms after a caller who paused mid-number was cut off; it adds up to 0.45 s to each reply), linear delay 450 ms, silence hangup 20 s so a 4.8 s tool call never ends the call, call limit 7 minutes, noise cancellation 85.
- **Hangup prompt:** Bolna's default ends the call on "thank you". Mine needs a clear goodbye and no pending booking or ticket, or the handoff line "I'll end this call now".
- **English only, Hindi kept for the pilot:** I built Hindi as version 2 and made it live for about 14 minutes. All 7 chats passed and one web call finished correctly, but another ended with a transcription error when the caller moved between languages. A dropped call is worse than no Hindi, so I restored English version 1. For the pilot, the plan is one language per call.
- **How versions are tested:** Bolna's chat runs the live version, even when it is opened while editing another version. A new version has to be made live before chat tests count, so I check the version label in the call history.
- **Ending a normal call:** the agent now calls `end_call` itself when the caller says no, thanks or goodbye. Before this it could say goodbye and stay on the line. This works in chat; voice rerun pending.
