# Privacy manifest

The release allowlist contains eight ordinary text files. All example records are fictional. Schedule timing fields are placeholders.

- `README.md`
- `PRIVACY.md`
- `roles/README.md`
- `instructions/handoff.md`
- `projects/sample/task.json`
- `projects/sample/review.json`
- `schedules/README.md`
- `schedules/templates.json`

## Allowed public destinations

Only these exact public addresses are allowed. Reject additional paths, redirects in the link text, query strings and fragments.

- `https://github.com/phase-constellation/constellation-seed`
- `https://github.com/phase-constellation/constellation-multi-agent-example`
- `https://tkramsin.github.io/constellation/`

## Check a clean copy

1. Compare every file, including hidden files, with the list above. Reject extra files, links, executable modes, automation and history. Publish only reviewed file contents in a fresh repository.
2. Inspect the text for personal details, account names, private source references, real messages, credentials and unlisted addresses. Stop if any appear.
3. Open each relative Markdown link locally. Compare each external link with the three entries above.
4. Parse all three JSON files. Both records must be fictional and name the same task. Recount the shapes. A matching count of three passes and a count of four fails.
5. Check that both schedule entries have enabled set to false and only placeholder timing fields. Never import these examples into a live service.

Keep private adaptations separate. Review any future public additions as new material.
