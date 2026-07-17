"""Assess simulated VDI sessions and recommend support actions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def assess(session: dict) -> list[str]:
    issues: list[str] = []
    if session["status"] != "connected":
        issues.append("Session is not connected; verify broker and network reachability")
    if session["cpu_percent"] >= 90:
        issues.append("CPU saturation; inspect runaway processes or resize the desktop")
    if session["memory_percent"] >= 90:
        issues.append("Memory pressure; close heavy apps or increase assigned memory")
    if session["latency_ms"] >= 150:
        issues.append("High latency; test VPN, Wi-Fi, and gateway path")
    if not session["profile_loaded"]:
        issues.append("Profile load failure; check profile store permissions and availability")
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sessions_file", type=Path)
    args = parser.parse_args()
    sessions = json.loads(args.sessions_file.read_text(encoding="utf-8"))

    unhealthy = 0
    for session in sessions:
        issues = assess(session)
        status = "HEALTHY" if not issues else "ACTION NEEDED"
        unhealthy += bool(issues)
        print(f"\n{session['session_id']} | {session['user']} | {status}")
        for issue in issues:
            print(f"- {issue}")
    print(f"\nSummary: {len(sessions)} checked, {unhealthy} need attention")


if __name__ == "__main__":
    main()
