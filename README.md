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

Web voice calls: 11 connected, 6 pass and 5 fail. One more attempt never connected.

| Time | Execution | Version | Result |
|---|---|---|---|
| 11:39 | 16df3723 | English, 250 ms wait | Fail: cut in while the caller said the number, verified on the fifth try |
| 11:41 | 1d330409 | English, 250 ms wait | Pass: booked once after a clear yes (test 1) |
| 11:44 | 8ad0f97b | English, 250 ms wait | Fail: right ticket, but did not end the call by itself |
| 12:33 | cd23adde | Hindi trial | Pass: right ticket, ended the call itself |
| 12:36 | 3e3c8b6c | Hindi trial | Fail: transcription error when the language switched |
| 12:46 | 494a6103 | English, 700 ms wait | Pass: "let me think" did not book, then booked once after yes and ended the call. It was slow and repeated itself |
| 12:58 | dc6314a8 | English, final settings | Pass: number with no cut-off, slow lookup called once, ended the call itself |
| 13:17 | e3ea0e67 | English, final settings | Fail: the caller heard broken audio and no caller speech was logged. Ended by inactivity |
| 13:18 | f7eba27c | English, final settings | Pass: number taken on the third try, booked once after yes, ended the call itself |
| 13:23 | 5dc825f1 | English, final settings | Fail: the caller had trouble connecting and hung up after 14 seconds |
| 13:27 | 8f866f33 | English, final settings | Pass: interrupted while listing times, stopped, took the new slot, asked for a clear yes, booked once and ended the call |

Latency from final transcript to first audio: final settings, median 0.64 s and worst 1.17 s over 32 replies in 3 calls. The 12:46 call: median 0.92 s and worst 2.73 s over 19 replies. The first three calls: median 0.62 s and worst 2.02 s over 25 replies. This leaves out the end-of-speech wait (now 500 ms) and the network, so callers wait longer.

Chat tests: 13 of 13 required and 10 of 11 extra cases pass in chat. The 11th, interruption, passed by voice at 13:27. Test 11 is judged against the changed rule: end the call, no transfer. Tool logs were checked for 19 of these 23; the other 4 were judged from the transcript. All 13 required tests were rerun in chat on the final settings from 13:01. Tests 1 to 9, 11 and 12 (by voice at 12:58) passed. Test 10 passed at 12:55. Test 13 failed once, was fixed at 13:06 and then passed 5 of 5 reruns. See `test_log.csv`.

## Known limits

- The data is mock data from the Mesa Sandbox API.
- There is no live transfer. The case PDF lists Transfer Call after the ticket. The requirement was later changed to ending the call, so the agent raises the ticket, reads its number and callback time, and ends the call.
- The callback time comes from the sandbox ticket. It is mock data, so nobody really calls back.
- The agent ends the call itself with Bolna's `end_call`. This worked in all four completed English web calls from 12:46 on. The English ticket ending is proven in chat only; by voice it was proven in the Hindi trial. While she says her last line, callers cannot interrupt. If `end_call` misses, the 20-second silence limit ends the call.
- Callers who pause while saying their number can be cut off. At 250 ms it took five tries. The wait is now 500 ms: one web call had no cut-off, which is a small sample.
- The agent sometimes drops a repeated zero when it reads a number back. This happened once in the last test 13 reruns. The caller is asked to confirm, but may not notice.
- Background speech can be picked up as the caller. In the 12:46 call this made the agent ask for the pickup time again and again.
- Two of the last four web calls had broken audio or trouble connecting. The cause is not known. It may be the caller's Bluetooth earbuds or network.
- English only. Hindi was built and tried, but a call failed when the language switched. It is planned for the pilot. [Hear 52 seconds of the Hindi trial call](https://warranty-voice-agent-demo.vercel.app/call-hindi-trial.mp3).
