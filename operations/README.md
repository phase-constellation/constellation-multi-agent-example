# Rehearse a stalled assignment

This optional exercise builds on the [private starter](../README.md). Use a separate fictional run of the shape task. Leave the completed starter receipt untouched. Nothing runs automatically.

1. Read the [operating agreement](../CONSTITUTION.md) and [registration steps](registration.md). Pick distinct workers and reviewers on paper.
2. Compare the [intake](intake.json) and [mailbox envelope](envelope.json). Walk through [delivery and recovery](recovery.md). Try delivering the same envelope twice.
3. From the root of your confirmed private copy, use Python 3.9 or later to run both checks.

```sh
python3 -I -B scripts/bootstrap.py --private-sample
python3 -I -B operations/rehearse.py --private-sample
```

The flag is your own confirmation. Neither check inspects repository visibility. Expect the original sample to pass and the new rehearsal to finish with one accepted receipt after a verified handoff. The second check uses synthetic ticks and memory only. It cannot test real provider identity, downtime, costs or concurrent storage.

## File boundaries

Use the [starter allowlist](../PRIVACY.md) for the original 25 files. This independent supplement permits exactly these six additional regular files under this directory.

- `README.md`
- `registration.md`
- `recovery.md`
- `intake.json`
- `envelope.json`
- `rehearse.py`

Review both lists separately before combining. Keep the same privacy rules and public destination restrictions. Do not include local configuration, history, real records or automation.
