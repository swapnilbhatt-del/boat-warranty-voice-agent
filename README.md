# Warranty replacement voice agent

An inbound voice agent for a boAt case study. It verifies the caller, checks the warranty and books a free replacement pickup, or raises a ticket with a callback time and ends the call.

Student project for Mesa School of Business. Mock data. Not affiliated with boAt.

- **Call link:** https://warranty-voice-agent-demo.vercel.app
- **Bolna agent ID:** `2a3bf045-b463-4322-a9c6-d5dc13b9bbeb`

## Architecture

```mermaid
flowchart LR
  C[Caller] <--> W[Web call page]
  W <--> STT
  subgraph Bolna
    STT[Speech to text] --> LLM[Language model] --> TTS[Text to speech]
  end
  TTS --> W
  LLM -->|verify, warranty, slots, status| API[Mesa Sandbox API]
  LLM -->|only after a clear yes| B[book_replacement] --> API
  LLM -->|cases for a person| T[raise_ticket] --> API
  T --> E[Read ticket and callback time, end the call]
```

## Setup

1. Create a Bolna agent and paste in `agent/prompt.md`.
2. Add each tool in `tools.json` as a custom function. Replace `<CLASS_KEY>` in Bolna only.
3. Do not add Transfer Call. This agent never dials a person.
4. Turn on "Hangup using a prompt" and paste in `agent/hangup_prompt.md`. Keep "Allow interruption" off for the final message, then save.
5. Create a web widget key for your domain, add it to `call-page/index.html` and deploy that folder.

## Results

Web calls so far: 3. One completed a booking (test 1). From final transcript to first audio over 25 replies: median 0.62 s, worst 2.02 s. This leaves out the end-of-speech wait and the network, so callers wait longer. These calls were made before the wait was raised to 700 ms.

Chat tests: 13 of 13 required and 10 of 11 extra cases pass. Test 11 is judged against the changed rule: end the call, no transfer. Tool logs were checked for 19 of these 23; the other 4 were judged from the transcript. After the handoff change, the handoff cases and tests 1, 5, 8 and 10 were rerun; the other results are from just before it. Voice calls have not been run yet. See `test_log.csv`.

## Known limits

- The data is mock data from the Mesa Sandbox API.
- There is no live transfer. The case PDF lists Transfer Call after the ticket. The requirement was later changed to ending the call, so the agent raises the ticket, reads its number and callback time, and ends the call.
- The callback time comes from the sandbox ticket. It is mock data, so nobody really calls back.
- The agent ends the call itself with Bolna's `end_call`. This works in chat after a ticket, but a voice rerun is still needed. If it misses, the 20-second silence limit ends the call.
- Callers who pause while saying their number can be cut off. In one web call it took five tries. The end-of-speech wait is now 700 ms, up from 250 ms, and this still needs a voice rerun.
