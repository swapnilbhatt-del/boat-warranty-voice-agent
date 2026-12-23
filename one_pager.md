# Warranty replacement voice agent: one-pager

Student project by Swapnil Bhatt, Section B, Mesa School of Business. Mock data. Not affiliated with boAt.

**Try it:** https://warranty-voice-agent-demo.vercel.app (mobile 9200000301, pincode 560102, "My Airdopes have no sound")

## Problem and buyer

Every faulty product starts the same checks: who is calling, which order, is it in warranty, when can we collect it. The buyer is boAt's head of customer support. The agent does these checks by voice, books a free pickup only after a clear yes, and raises a ticket for cases that need a person.

## Results on 23 December 2026

| Measure | Result |
|---|---|
| Required tests | 13 of 13 pass in chat. Tests 1, 10 and 12 also passed by voice |
| Extra edge cases | 10 of 11 pass in chat. Interruption is only partly proven |
| Test 11, handoff | Judged against the changed rule: raise a ticket and end the call, no transfer |
| Bookings without a clear yes | None seen in our tests |
| Web voice calls | 7 connected: 4 pass, 3 fail. The one on the final settings passed |

Some passes were judged from the transcript only, and not every test was rerun after the last prompt change. The full list is in `test_log.csv`.

## Latency

- **Median 0.57 s, worst 1.17 s**, over 7 replies in the web call on the final settings. The worst reply in any English call was 2.73 s.
- This is the time from final transcript to first audio. It leaves out the network and the wait to be sure the caller has finished.
- That wait is 0.5 s. We tried 0.25 s (cut callers off) and 0.7 s (felt slow).
- The slowest step is a slow system: the slow test record takes about 4.7 s to answer. The agent says a short waiting line.

## Cost and business case

- **Agent cost:** about $0.04 a minute, from 7 connected web calls ($0.682 for 17.7 minutes). This matches [Bolna's](https://www.bolna.ai/pricing) Value rate.
- **Human cost:** ₹25 to ₹30 a minute ([Edesy](https://edesy.in/blog/ai-vs-human-call-center-cost-comparison-india-2026.md), a vendor blog).
- The case below uses Bolna's Value rate of ₹3.68 a minute, which is the rate this agent runs on.

| Per month | Low | Base | High |
|---|---|---|---|
| Calls (1%, 2%, 4% of 34 million units a year) | 28,333 | 56,667 | 113,333 |
| Share the agent resolves | 40% | 60% | 75% |
| Net saving | ₹5.4 lakh | ₹21.8 lakh | ₹64.0 lakh |
| Payback on ₹5 lakh setup | 0.9 months | 0.2 months | 0.1 months |

Saving = calls × resolved share × (human cost − agent cost) − agent cost of calls passed to people. Units are from [Outlook Business](https://www.outlookbusiness.com/start-up/news/boat-parent-imagine-marketing-files-updated-drhp-for-1500-cr-ipo). Call volume, resolved share, 3-minute length and setup cost are **estimates**, because boAt does not publish them.

## Known limits

- All data is mock data, so nobody really calls back.
- There is no live transfer. The agent gives a ticket number and callback time, then ends the call.
- English only. A Hindi version passed 7 chats and one web call, but another call failed when the language switched. It is planned for the pilot.
- Callers who pause mid-number were cut off in one early call. With the longer wait, one call had no cut-off. That is a small sample.
- Background speech can confuse the agent.

## The ask

A four-week pilot on one product line. **Go** if 60% or more of eligible calls end in a booking or a correct answer without a person. **Stop** the same day if any booking happens without a clear yes. Both targets are proposals.
