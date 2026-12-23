# Warranty replacement voice agent: one-pager

Student project by Swapnil Bhatt, Section B, Mesa School of Business. Mock data. Not affiliated with boAt.

**Try it:** https://warranty-voice-agent-demo.vercel.app (mobile 9200000301, pincode 560102, "My Airdopes have no sound")

## Problem and buyer

Every faulty product starts the same checks: who is calling, which order, is it in warranty, when can we collect it. The buyer is boAt's head of customer support. The agent does these checks by voice, books a free pickup only after a clear yes, and raises a ticket for cases that need a person.

## Results on 23 December 2026

| Measure | Result |
|---|---|
| Required tests | 13 of 13 pass. Test 1 by web call, the rest in chat |
| Extra edge cases | 10 of 11 pass in chat. The interruption test: [PENDING VOICE] |
| Test 11, handoff | Judged against the changed rule: raise a ticket and end the call, no transfer |
| Bookings without a clear yes | None seen in our tests |
| Web calls on the final version | [PENDING VOICE] |

Some passes were judged from the transcript only, and not every test was rerun after the last prompt change. The full list is in `test_log.csv`.

## Latency

- **Median 0.62 s, worst 2.02 s**, over 25 replies in 3 English web calls.
- This is the time from final transcript to first audio. It leaves out the network and the wait to be sure the caller has finished.
- That wait was later raised to 0.7 s, so callers wait longer than these numbers. New figures: [PENDING VOICE].
- The slowest step is a slow system: the slow test record takes about 4.7 s to answer. The agent says a short waiting line.

## Cost and business case

- **Agent cost:** about $0.04 a minute, from 5 connected web calls ($0.454 for 11.6 minutes). This matches [Bolna's](https://www.bolna.ai/pricing) Value rate.
- **Human cost:** ₹25 to ₹30 a minute ([Edesy](https://edesy.in/blog/ai-vs-human-call-center-cost-comparison-india-2026.md), a vendor blog).
- The case below uses Bolna's higher Standard rate of ₹5.52 a minute, to be careful.

| Per month | Low | Base | High |
|---|---|---|---|
| Calls (1%, 2%, 4% of 34 million units a year) | 28,333 | 56,667 | 113,333 |
| Share the agent resolves | 40% | 60% | 75% |
| Net saving | ₹3.8 lakh | ₹18.7 lakh | ₹57.7 lakh |
| Payback on ₹5 lakh setup | 1.3 months | 0.3 months | 0.1 months |

Saving = calls × resolved share × (human cost − agent cost) − agent cost of calls passed to people. Units are from [Outlook Business](https://www.outlookbusiness.com/start-up/news/boat-parent-imagine-marketing-files-updated-drhp-for-1500-cr-ipo). Call volume, resolved share, 3-minute length and setup cost are **estimates**, because boAt does not publish them.

## Known limits

- All data is mock data, so nobody really calls back.
- There is no live transfer. The agent gives a ticket number and callback time, then ends the call.
- English only. A Hindi version passed 7 chats and one web call, but another call failed when the language switched. It is planned for the pilot.
- Callers who pause mid-number were cut off in one early call. The longer wait should help: [PENDING VOICE].

## The ask

A four-week pilot on one product line. **Go** if 60% or more of eligible calls end in a booking or a correct answer without a person. **Stop** the same day if any booking happens without a clear yes. Both targets are proposals.
