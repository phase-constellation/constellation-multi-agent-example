# Constellation Multi-Agent Example

Use `constellation-multi-agent-example` to practice a handoff. A **Cross-Platform Constellation** starts by coordinating across tools. An **Organically Grown Constellation** starts with one workflow and adds roles as needed. Both can grow to multiple agents. Try one small handoff on paper before connecting any tools. Nothing runs automatically. No account, service or scheduler is required.

**Choosing tools?** Start with the [Constellation Seed adaptive platform discovery guide](https://github.com/phase-constellation/constellation-seed/blob/main/references/adaptive-platform-discovery.md) to compare current capabilities, access requirements and costs against your goals.

**Practicing recovery?** Try the [operations rehearsal](operations/README.md) to handle a missed pickup, a duplicate offer and a worker handoff. It processes fictional events sequentially in memory. It cannot verify production concurrency or a live scheduler wake.

## Start privately

1. Select **Use this template** and **Create a new repository**. Choose your own owner and **Private** visibility. If the template option is unavailable, copy just the [listed files](PRIVACY.md) into a new private repository with fresh history.
2. Confirm the new repository is private and check who can read it. Keep real records out of this public example, including issues and pull requests.
3. Read the [roles](roles/README.md) and [handoff instructions](instructions/handoff.md). Walk through the [fictional task](projects/sample/task.json) and compare your result with the [sample review](projects/sample/review.json).
4. In your private copy, set your own scope and review rules. Leave [schedule examples](schedules/README.md) disabled until separately authorized. Keep secrets outside Git.

## Practice in a private copy

Read the [operating agreement](CONSTITUTION.md) and [agent instructions](AGENTS.md). Follow the [sample queue](work/README.md) through the receipt. The [roster](roster/README.md) includes a backup exercise.

After confirming privacy, run the optional [local check](scripts/bootstrap.py) from the template root with Python 3.9 or later.

```sh
python3 -I -B scripts/bootstrap.py --private-sample
```

The flag records your confirmation for this run. The script cannot verify repository visibility. It reads only the bundled sample files, writes nothing and makes no network calls. Expect three shapes, a released claim, a skipped repeat, a standby backup and six disabled schedules. A failure means stop and inspect the sample before adapting it.

## Public references

- [Constellation Seed](https://github.com/phase-constellation/constellation-seed)
- [Constellation Multi-Agent Example](https://github.com/phase-constellation/constellation-multi-agent-example)
- [Project website](https://tkramsin.github.io/constellation/)
