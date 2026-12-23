# Warranty replacement voice agent

An inbound voice agent for a boAt case study. It verifies the caller, checks the warranty and books a free replacement pickup, or raises a ticket and hands over to a person.

Student project for Mesa School of Business. Mock data. Not affiliated with boAt.

- **Call link:** https://warranty-voice-agent-demo.vercel.app
- **Bolna agent ID:** added once the agent is created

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
  LLM -->|raise_ticket, then transfer| H[Human desk]
```

## Setup

1. Create a Bolna agent and paste in `agent/prompt.md`.
2. Add each tool in `tools.json` as a custom function. Replace `<CLASS_KEY>` in Bolna only.
3. Add the Transfer Call tool with your own number in +91 format.
4. Set the temperature to 0.2 or lower and save.
5. Create a web widget key for your domain, add it to `call-page/index.html` and deploy that folder.

## Results

Tests have not been run yet. See `test_log.csv`.

## Known limits

- The data is mock data from the Mesa Sandbox API.
- Transfer to a person has not been tested yet.
