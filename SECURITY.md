# Security policy

This repository is a discrete-event simulation of a Kafka, Flink and Iceberg pipeline. It runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- Code in `src/`, `scripts/` and `tests/` that executes untrusted input, writes outside the `output/` folder it documents, or reads a secret.
- A vulnerable dependency (see `requirements.txt`) that matters for running the code.
- The `Dockerfile` or the workflows in `.github/workflows/` doing something they do not document.
- Personal or secret data that was published by mistake.

Modelling or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/mit508-techgrowth-des/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is possible, crediting the reporter unless they ask otherwise. The archived release v1.0.0 is not patched; a correction goes in the main branch.

## Supported versions

Only the main branch is maintained, and only for the issues above.
