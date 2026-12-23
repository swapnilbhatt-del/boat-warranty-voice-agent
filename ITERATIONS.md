# Iterations

| When (23 Dec) | What failed or changed | Fix |
|---|---|---|
| 10:39 | No failure. 27 API checks matched the case, including the 4.8 s slow record. | None needed |
| 10:45 | `prompt.md` and `PROMPT.md` are the same file on macOS, so the agent prompt overwrote the build brief and was left out of the first commits. | Brief restored from the session log. Agent prompt moved to `agent/prompt.md` |
| 11:00 | Test 4: the caller said "it does not charge" and the agent asked about the problem twice more. | Prompt: if the words fit one issue, go straight to the warranty check |
| 11:00 | Test 13: the agent said "let me try one more time" and stopped. | Prompt: retry in the same turn, silently, then offer a ticket |
| 11:01 | Test 22: after two wrong pincodes it asked a third time. | Prompt: after the second failure, offer a ticket |
| 11:03 | Test 5: asked "did they get wet recently?" instead of checking the warranty. | Prompt: water damage counts at any time. Model changed |
| 11:04 | Test 14: Gemma offered Friday 25 December, which the API never returned. | Model changed to gpt-6-luna. Prompt: never name a day before the slots tool returns |
| 11:05 | The new model read the number back as "920, 000, 301", which drops a digit. | Prompt: read every digit one at a time, never group |
| 11:28 | An arrived-damaged run raised the ticket but never tried the transfer. The requirement also changed to ending the call. The prompt skipped the summary check on page 18 of the case. | Transfer Call removed. New handoff ending, new hangup prompt, summary confirmed before every ticket |
| 11:39 | Web call 16df3723: the caller paused while saying the number, and the agent cut in and asked four times. It verified on the fifth try. | End-of-speech wait raised from 250 to 700 ms at 12:00. Voice rerun needed |
| 11:44 | Web call 8ad0f97b: after "I'll end this call now" the agent stayed on the line until the caller spoke again, 28 seconds later. | Prompt: the agent calls end_call itself right after the ticket, then says the full message. Works in chat, voice rerun needed |
| 12:23 | Chats opened in the editor of Hindi version 2, which was not live, ran live version 1. The call history labelled them v1 and the logged prompt had no Hindi rule. | Those chats do not count as Hindi tests. Version 2 was made live at 12:27 for a short trial |
| 12:27 to 12:41 | Hindi trial. 7 of 7 chats passed (3 Hindi, 4 English). Web call cd23adde passed after some mishearing: ticket TKT-3094, and the agent ended the call itself. Web call 3e3c8b6c switched language four times and ended with "Transcription error" on the last switch. | English version 1 restored at about 12:41. Hindi is saved as version 2 and planned for the pilot |
| 12:41 | Chat 8dea10fe on English version 1: after a booking the agent said goodbye but did not call `end_call`. | Prompt: the closing step now calls `end_call` itself. Two chats then ended by themselves. Voice rerun pending |
| 12:46 | Web call 494a6103: correct booking and self-hangup, but replies felt slow (median 0.92 s plus a 0.7 s wait), it listed the pickup times five times, and it read the whole booking again while closing. | Wait cut from 700 to 500 ms, speaking speed 1.0 to 1.1, no repeated lists, one short goodbye line |
| 12:58 | No failure. Web call dc6314a8 on the final settings: no cut-off, slow lookup called once, ended the call itself. Median 0.57 s, worst 1.17 s over 7 replies. | None needed |
| 13:04 | Test 13 failed on a full rerun: after two server errors the agent said "please try again in a minute" and offered no ticket. | Prompt: always end that reply by offering a ticket. 5 of 5 reruns passed |
| 13:06 | One test 13 rerun read a number back with a zero missing (9 digits instead of 10). It did not happen in the other reruns. | Not fixed. Named as a known limit |
| 13:17 | Web call e3ea0e67: the caller heard broken audio on a restyled call page. | Went back to the original page. Cause not proven: a later call at 13:23 also had trouble connecting |
| 13:27 | No failure. Web call 8f866f33: the caller interrupted the pickup list and Riya stopped mid-sentence and took the new slot. | None needed. Test 16 now passes |
