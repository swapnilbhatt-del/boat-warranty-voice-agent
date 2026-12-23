# Warranty replacement voice agent: one-pager

Student project by Swapnil Bhatt, Section B, Mesa School of Business. Mock data. Not affiliated with boAt.

**Try it:** https://warranty-voice-agent-demo.vercel.app (mobile 9200000301, pincode 560102, "My Airdopes have no sound")

**Problem and buyer.** Every faulty product starts the same checks: who is calling, which order, is it in warranty, when can we collect it. The agent does these by voice, books a free pickup only after a clear yes, and raises a ticket when a person is needed. The buyer is boAt's head of customer support.

## Results, 23 December 2026

| Measure | Result |
|---|---|
| Required tests | 13 of 13 pass in chat. Tests 1, 10 and 12 also passed by voice |
| Extra edge cases | 11 of 11 pass: 10 in chat, interruption by voice |
| Web voice calls | 11 connected: 6 pass, 5 fail. Final settings: 3 pass, 2 fail on sound or connection |
| Bookings without a clear yes | None seen in our tests |
| Reply latency, final settings | Median 0.64 s, worst 1.17 s, over 32 replies. Worst in any English call: 2.73 s |

Latency runs from final transcript to first audio. It leaves out the network and the 0.5 s wait to be sure the caller has finished. Test 11 is judged against the changed rule: raise a ticket and end the call, no transfer. Some passes were judged from the transcript only (see `test_log.csv`).

## Business case

| Per month | Low | Base | High |
|---|---|---|---|
| Calls (1%, 2%, 4% of 34 million units a year) | 28,333 | 56,667 | 113,333 |
| Share the agent resolves | 40% | 60% | 75% |
| Net saving | ₹5.4 lakh | ₹21.8 lakh | ₹64.0 lakh |
| Payback on ₹5 lakh setup | 0.9 months | 0.2 months | 0.1 months |

Agent: ₹3.68 a minute, [Bolna's](https://www.bolna.ai/pricing) Value rate. Our 11 calls cost about $0.04 a minute. Person: ₹25 to ₹30 a minute ([Edesy](https://edesy.in/blog/ai-vs-human-call-center-cost-comparison-india-2026.md), a vendor blog). Units: [Outlook Business](https://www.outlookbusiness.com/start-up/news/boat-parent-imagine-marketing-files-updated-drhp-for-1500-cr-ipo). Call volume, resolved share, 3-minute length and setup cost are **estimates**.

## Known limits

- Mock data, so nobody really calls back. No live transfer.
- English only. Hindi passed 7 chats and one web call, but another call failed when the language switched. It is planned for the pilot.
- Only 11 voice calls, with one main speaker. Two of the last four had broken audio or trouble connecting, cause not known. Pauses mid-number and background speech can still confuse the agent.

## The ask

A four-week pilot on one product line. **Go** if 60% or more of eligible calls end in a booking or a correct answer without a person. **Stop** the same day if any booking happens without a clear yes. Both targets are proposals.
