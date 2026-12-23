"""Median and worst latency per turn from saved Bolna execution JSON.

Usage: python3 latency.py execution1.json [execution2.json ...]
Input is the response of GET /executions/{execution_id}.
Reports LLM first token + TTS first audio. This excludes STT, end-of-speech
wait and network, so it is lower than the delay a caller hears.
"""
import json
import statistics
import sys


def turns(execution):
    data = execution.get("latency_data") or {}

    def first(part):
        rows = (data.get(part) or {}).get("turns") or []
        return {r["turn"]: r["time_to_first_token"] for r in rows
                if r.get("time_to_first_token") is not None}

    llm, tts = first("llm"), first("synthesizer")
    return [(t, llm[t], tts[t]) for t in llm if t in tts]


def main(paths):
    totals = []
    for path in paths:
        with open(path) as f:
            rows = turns(json.load(f))
        for t, l, s in rows:
            print(f"{path} turn {t}: LLM {l:.0f} + TTS {s:.0f} = {l + s:.0f} ms")
            totals.append(l + s)
    if not totals:
        sys.exit("No turns with both LLM and TTS latency found.")
    print(f"\nTurns {len(totals)} | median {statistics.median(totals):.0f} ms | worst {max(totals):.0f} ms")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
