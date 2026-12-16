"""Replay the January checklist or stream its v1 sensor readings as JSON lines."""

import argparse
import json
import time
from datetime import datetime, timedelta, timezone

from .alerts import Monitor

DOGS = {"11": ("Luna", 45), "12": ("Rex", 50), "13": ("Milo", 55)}
# Each step lasts five seconds. Only Rex changes. A pause emits no event for him.
SCENARIO = (
    ["quiet"] * 2
    + ["noise", "quiet", "quiet"]
    + ["noise"] * 6
    + ["pause"] * 4  # 25 seconds between the last and next readings
    + ["quiet"] * 2
    + ["heat"] * 4
    + ["quiet"] * 2
)


def readings(at: datetime, mode: str):
    for kennel, (_, reference) in DOGS.items():
        if kennel == "12" and mode == "pause":
            continue
        yield {
            "version": 1,
            "kennelId": kennel,
            "observedAt": at.isoformat().replace("+00:00", "Z"),
            "temperatureC": 31 if kennel == "12" and mode == "heat" else 22,
            "noiseDb": 70 if kennel == "12" and mode == "noise" else reference,
            "motion": False,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="wait five seconds between samples")
    parser.add_argument("--json", action="store_true", help="print raw v1 events only")
    args = parser.parse_args()
    monitors = {key: Monitor(db) for key, (_, db) in DOGS.items()}
    start = datetime(2027, 1, 15, 10, tzinfo=timezone.utc)
    if not args.json:
        print("SIMULATION    11 Luna    12 Rex             13 Milo   Reason")
    for step, mode in enumerate(SCENARIO):
        if args.live and step:
            time.sleep(5)
        at = datetime.now(timezone.utc) if args.live else start + timedelta(seconds=step * 5)
        for event in readings(at, mode):
            if args.json:
                print(json.dumps(event), flush=True)
                continue
            monitor = monitors[event["kennelId"]]
            monitor.update(at, event["noiseDb"], event["temperatureC"], received_at=at)
        if not args.json:
            luna, rex, milo = monitors.values()
            status = f"Stale ({rex.status})" if rex.stale(at) else rex.status
            print(f"{step * 5:>3}s          {luna.status:<11}{status:<19}{milo.status:<10}{rex.reason or '-'}", flush=True)


if __name__ == "__main__":
    main()
