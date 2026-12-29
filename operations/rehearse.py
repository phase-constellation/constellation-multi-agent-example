"""One fictional outcome, processed sequentially. No persistence or calls."""
import json
import sys
from pathlib import Path


def require(ok, reason):
    if not ok:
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


def read(name):
    path = Path(__file__).resolve().parent / name
    require(path.resolve() == path and path.is_file(), "missing or linked fixture")
    return parse_sample(path.read_text(encoding="utf-8"))


def key(record):
    return record["project"], record["task"], record["revision"]


def offer(job, msg, ledger):
    require(job["fictional"] is True and msg["fictional"] is True
            and job["dispatch_enabled"] is False and job["spending_allowed"] is False,
            "unsafe intake")
    require(key(job) == key(msg) == ("practice", "count-shapes", 1)
            and type(job["revision"]) is type(msg["revision"]) is int
            and job["input"] == ["circle", "square", "triangle"]
            and job["audience"] == "practice roles only"
            and job["acceptance"] == "Independently count every entry once.",
            "scope")
    require(msg["kind"] == "offer" and msg["sender"] == "domain-lead"
            and msg["recipient"] == "counter" and msg["scope"] == "local list only"
            and type(msg["generation"]) is int and msg["generation"] == 1, "route")
    claim = ledger.setdefault(key(job), dict(generation=1, worker="counter",
                                             stage="offered", tick=0))
    require(valid_claim(claim), "invalid claim counters")
    return claim


def valid_claim(claim):
    return (isinstance(claim, dict)
            and type(claim.get("generation")) is int and claim["generation"] > 0
            and type(claim.get("tick")) is int and claim["tick"] >= 0)


def current(claim, generation):
    return valid_claim(claim) and type(generation) is int and generation == claim["generation"]


def watch(claim, now):
    if not valid_claim(claim) or type(now) is not int or now < claim["tick"]:
        return "verify"
    if claim["stage"] == "accepted":
        return "skip"
    last = claim["tick"]
    threshold = {"offered": 2, "working": 3}.get(claim["stage"])
    if threshold is None or now - last >= threshold:
        return "verify"
    return "wait"


def pickup(claim, generation, worker, now):
    if (not current(claim, generation) or claim["stage"] != "offered"
            or worker != claim["worker"] or type(now) is not int or now < claim["tick"]):
        return False
    claim.update(stage="working", tick=now)
    return True


def transfer(claim, generation, now, stopped, authorized):
    if (not current(claim, generation) or claim["stage"] != "working"
            or stopped is not True or authorized is not True
            or type(now) is not int or now < claim["tick"]):
        return False
    claim.update(worker="replacement", generation=generation + 1,
                 stage="offered", tick=now)
    return True


def review(job, claim, generation, worker, count, reviewer):
    if (not current(claim, generation) or claim["stage"] != "working"
            or worker != claim["worker"] or reviewer != "reviewer"
            or reviewer == worker or type(count) is not int
            or count != len(job["input"])):
        return False
    claim.update(stage="accepted", receipt=(generation, reviewer, count))
    return True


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
    require(sys.argv[1:] == ["--private-sample"], "confirm private sample")
    check_duplicate_guard()
    job, msg = read("intake.json"), read("envelope.json")
    # Python treats True and 1.0 as equal to 1. Neither is a valid counter.
    for bad in (True, False, 1.0, 0.5):
        probe = offer(job, msg, {})
        before = probe.copy()
        require(not pickup(probe, bad, "counter", 1)
                and not pickup(probe, 1, "counter", bad)
                and watch(probe, bad) == "verify" and probe == before, "pickup types")
        require(pickup(probe, 1, "counter", 0), "test setup")
        before = probe.copy()
        require(not transfer(probe, bad, 1, True, True)
                and not transfer(probe, 1, bad, True, True)
                and not review(job, probe, bad, "counter", 3, "reviewer")
                and probe == before, "handoff types")

    ledger = {}
    c = offer(job, msg, ledger)
    require(offer(job, msg, ledger) is c and len(ledger) == 1, "duplicate")
    require([watch(c, t) for t in (1, 2, None)] == ["wait", "verify", "verify"],
            "pickup deadline")
    require(pickup(c, 1, "counter", 2), "pickup")
    require(not pickup(c, 1, "counter", 4), "repeat pickup")
    require([watch(c, t) for t in (1, 4, 5)] == ["verify", "wait", "verify"],
            "progress deadline")
    require(not transfer(c, 1, 5, False, True), "unconfirmed stop")
    require(not transfer(c, 1, 5, True, False), "missing authority")
    require(transfer(c, 1, 5, True, True), "handoff")
    require(offer(job, msg, ledger) is c and c["generation"] == 2, "stale offer")
    require(not pickup(c, 1, "counter", 6), "late pickup")
    require(pickup(c, 2, "replacement", 6), "new pickup")
    require(not transfer(c, 1, 6, True, True), "replayed handoff")
    require(not review(job, c, 1, "counter", 3, "reviewer"), "late output")
    require(not review(job, c, 2, "replacement", 3, "replacement"), "self-review")
    require(not review(job, c, 2, "replacement", 4, "reviewer"), "wrong count")
    require(review(job, c, 2, "replacement", 3, "reviewer"), "acceptance")
    require(not review(job, c, 2, "replacement", 3, "reviewer"), "repeat review")
    require(watch(offer(job, msg, ledger), 8) == "skip"
            and len(ledger) == 1 and c["receipt"] == (2, "reviewer", 3), "repeat")
    print("PASS: one claim, verified handoff, one accepted receipt, replay skipped.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, AttributeError, OSError, RecursionError):
        raise SystemExit("HOLD: malformed or unreadable fixture") from None
