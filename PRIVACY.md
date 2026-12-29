# Privacy manifest

This combined release contains exactly **31 regular files**. The 25 starter files and six operations files below form the complete allowlist. All records are fictional. Both Python exercises require manual invocation.

## Starter files (25)

- `AGENTS.md`
- `CONSTITUTION.md`
- `PRIVACY.md`
- `README.md`
- `claims/sample.json`
- `instructions/handoff.md`
- `mailboxes/sample.json`
- `policies/capacity.md`
- `projects/README.md`
- `projects/sample/review.json`
- `projects/sample/task.json`
- `receipts/sample.json`
- `roles/README.md`
- `roster/README.md`
- `roster/agents/backup.md`
- `roster/agents/domain-lead.md`
- `roster/agents/follower.md`
- `roster/agents/lead.md`
- `roster/agents/reviewer.md`
- `schedules/README.md`
- `schedules/templates.json`
- `scripts/bootstrap.py`
- `skills/count-list/README.md`
- `state/current-lead.json`
- `work/README.md`

## Operations rehearsal (6)

- `operations/README.md`
- `operations/envelope.json`
- `operations/intake.json`
- `operations/recovery.md`
- `operations/registration.md`
- `operations/rehearse.py`

## Allowed public destinations

Allow only the four exact addresses below. Reject additional paths, query strings, fragments and unlisted destinations.

- `https://github.com/phase-constellation/constellation-seed`
- `https://github.com/phase-constellation/constellation-multi-agent-example`
- `https://tkramsin.github.io/constellation/`
- `https://github.com/phase-constellation/constellation-seed/blob/main/references/adaptive-platform-discovery.md`

## Check a clean copy

1. Compare every file, including hidden files, with the two lists above. Reject extra files, symbolic links, executable modes, automatic triggers and history. Publish only reviewed file contents in a fresh repository.
2. Inspect the text for personal details, private account names, private source references, real messages, credentials and unlisted addresses. Stop if any appear.
3. Open each relative Markdown link locally. Compare each external link with the four entries above.
4. Parse all JSON files. Verify the five starter task records refer to the same fictional task. Recount the shapes. A count of three should pass and a count of four should fail. Check that the separate rehearsal intake and envelope agree on project, task and revision.
5. Confirm all six schedule templates are disabled and timing fields remain placeholders. Keep dispatch, automatic takeover and rehearsal spending disabled.

Keep private adaptations separate. Review any future public additions as new material.
