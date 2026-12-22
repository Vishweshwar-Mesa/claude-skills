#!/usr/bin/env python3
"""Latency and cost numbers for the voice exam one-pager.

Usage:
  voice_metrics.py --latency-ms 900 1200 1500 ... \
      --cost-per-min 4.5 --call-minutes 3 --resolved-rate 0.7 --human-cost 45
  voice_metrics.py --latency-file latencies.txt ...   (one number per line, ms)

Inputs come from YOUR measurements: per-turn delays from Bolna Call History
(Timeline / Execution logs) and Cost per min from the agent header. The script
invents nothing: any missing group is skipped, and the output says so.
Prints a markdown block to paste in the README and one-pager.
"""
import argparse
import math
import statistics
import sys


def percentile(values, p):
    """Nearest-rank percentile (p in 0..100) on a non-empty list."""
    s = sorted(values)
    k = max(1, math.ceil(p / 100 * len(s)))
    return s[k - 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--latency-ms", nargs="*", type=float, default=[], help="per-turn latencies in ms")
    ap.add_argument("--latency-file", help="text file, one latency (ms) per line")
    ap.add_argument("--tool-ms", nargs="*", type=float, default=[], help="tool-call times in ms (filler line to answer)")
    ap.add_argument("--cost-per-min", type=float, help="Rs per minute from the Bolna header")
    ap.add_argument("--call-minutes", type=float, help="average call length in minutes")
    ap.add_argument("--resolved-rate", type=float, help="share of calls fully resolved, 0..1")
    ap.add_argument("--human-cost", type=float, help="Rs per human call (from the pack, or labelled example)")
    ap.add_argument("--calls-per-day", type=int, help="optional volume for a daily cost line")
    a = ap.parse_args()

    lat = list(a.latency_ms)
    if a.latency_file:
        with open(a.latency_file) as f:
            lat += [float(x) for x in f.read().split() if x.strip()]

    out = ["## Metrics (measured)", ""]
    skipped = []

    if lat:
        out += [
            f"- Turns measured: {len(lat)}",
            f"- Latency median: {statistics.median(lat):.0f} ms",
            f"- Latency p95 (worst-case guide): {percentile(lat, 95):.0f} ms",
            f"- Latency slowest turn: {max(lat):.0f} ms",
        ]
        slow = [x for x in lat if x >= 3000]
        out.append(f"- Turns at or above 3 s (the brief's silence red line): {len(slow)}")
        if len(lat) < 10:
            out.append("- Note: fewer than 10 turns; treat percentiles as indicative only.")
    else:
        skipped.append("latency (no --latency-ms or --latency-file)")

    if a.tool_ms:
        out += [
            f"- Tool-call time median: {statistics.median(a.tool_ms):.0f} ms, p95: {percentile(a.tool_ms, 95):.0f} ms, n={len(a.tool_ms)}",
        ]
    else:
        skipped.append("tool-call time (no --tool-ms)")

    if a.cost_per_min is not None and a.call_minutes is not None:
        per_call = a.cost_per_min * a.call_minutes
        out.append(f"- Cost per call: Rs {per_call:.2f} ({a.cost_per_min} per min x {a.call_minutes} min)")
        if a.resolved_rate:
            if not 0 < a.resolved_rate <= 1:
                sys.exit("--resolved-rate must be between 0 and 1")
            per_res = per_call / a.resolved_rate
            out.append(f"- Cost per resolved call: Rs {per_res:.2f} (at {a.resolved_rate:.0%} resolved)")
            if a.human_cost:
                saving = a.human_cost - per_res
                out.append(f"- Human cost per call: Rs {a.human_cost:.2f}; saving per resolved call: Rs {saving:.2f}")
                if saving <= 0:
                    out.append("- WARNING: agent is not cheaper per resolved call. Say so; do not hide it.")
        else:
            skipped.append("cost per resolved call (no --resolved-rate)")
        if a.calls_per_day:
            out.append(f"- At {a.calls_per_day} calls a day: Rs {per_call * a.calls_per_day:,.0f} a day (before resolution adjustment)")
    else:
        skipped.append("cost (needs --cost-per-min and --call-minutes)")

    if skipped:
        out += ["", "Skipped, because inputs were not given: " + "; ".join(skipped)]
    out += ["", "Label any number that did not come from your own calls as 'example'."]
    print("\n".join(out))


if __name__ == "__main__":
    main()
