"""Read only the bundled examples. No network, writes or scheduler."""
import json
from pathlib import Path
import sys


def require(condition, reason):
    if not condition:
        raise SystemExit("HOLD: " + reason)


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        require(name not in result, "duplicate JSON key")
        result[name] = value
    return result


def reject_number(_):
    # These fixtures use integers only, including generation and tick values.
    raise SystemExit("HOLD: non-integer JSON number")


def parse_sample(text):
    return json.loads(text, object_pairs_hook=unique_object,
                      parse_float=reject_number, parse_constant=reject_number)


def check(read):
    task = read("projects/sample/task.json")
    review = read("projects/sample/review.json")
    note = read("mailboxes/sample.json")
    claim = read("claims/sample.json")
    receipt = read("receipts/sample.json")
    lead = read("state/current-lead.json")
    for record in (task, review, note, claim, receipt):
        require(record.get("fictional") is True and record.get("task") == "count-shapes",
                "unexpected sample")
    require(task["shapes"] == ["circle", "square", "triangle"], "input changed")
    counts = (review["worker_result"], review["independent_count"], receipt["result"])
    require(all(type(n) is int and n == len(task["shapes"]) for n in counts), "count mismatch")
    require(note["from_role"] == "domain-lead" and note["to_role"] == claim["role"] == "follower"
            and claim["pickup_confirmed"] is True and claim["state"] == "released", "claim")
    require(receipt["reviewer"] == "reviewer" and receipt["decision"] == review["decision"] == "accept"
            and receipt["evidence"] == "projects/sample/review.json"
            and receipt["next"] == "skip-repeat", "review")
    require(lead["fictional"] is True and lead["lead"] == "lead" and lead["backup"] == "backup"
            and lead["backup_state"] == "standby" and lead["heartbeat"] == "simulated"
            and lead["automatic_takeover"] is False and lead["dispatch_enabled"] is False, "lead state")
    entries = read("schedules/templates.json")
    expected = {"lead", "domain-lead", "follower", "reviewer", "backup", "heartbeat"}
    require(len(entries) == len(expected) and {e["role"] for e in entries} == expected, "roles")
    for entry in entries:
        require(set(entry) == {"role", "prompt", "enabled", "cadence", "time_zone"}
                and entry["enabled"] is False and entry["cadence"] == "<CHOOSE_CADENCE>"
                and entry["time_zone"] == "<CHOOSE_TIME_ZONE>"
                and isinstance(entry["prompt"], str) and entry["prompt"].strip(), "schedule")


def check_duplicate_guard():
    for sample in ('{"a":0,"a":1}', '[{"nested":{"a":0,"a":1}}]'):
        try:
            parse_sample(sample)
        except SystemExit as error:
            if str(error) == "HOLD: duplicate JSON key":
                continue
            raise
        raise SystemExit("HOLD: duplicate key accepted")


def main():
    require(sys.argv[1:] == ["--private-sample"], "confirm a private sample with --private-sample")
    check_duplicate_guard()
    root = Path(__file__).resolve().parents[1]

    def read(name):
        path = root / name
        require(path.resolve() == path and path.is_file(), "missing or linked sample")
        return parse_sample(path.read_text(encoding="utf-8"))

    check(read)
    print("PASS: three shapes, claim released, skip repeat, backup standing by, six schedules off.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, AttributeError, OSError, RecursionError):
        raise SystemExit("HOLD: malformed or unreadable fixture") from None
