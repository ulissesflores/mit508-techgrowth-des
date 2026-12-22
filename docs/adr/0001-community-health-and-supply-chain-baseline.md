<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 1. Community-health files and a supply-chain baseline

- Status: accepted
- Date: 2026-12-22

## Context

The repository is public, carries a DOI and is cited. It had a licence and citation metadata but no contribution guide,
code of conduct, security policy, issue forms, static analysis, update proposals or supply-chain scoring, and its CI used
unpinned actions with a default token. It has one maintainer, no service and no hash seal; a personal e-mail address in a
public file would expose data without a need.

## Decision

1. `CONTRIBUTING.md` (English) and its four translations in `docs/community/` (pt-BR, es, it, he) state the gate the CI
   runs and three rules specific to a seeded simulation: published numbers come from `output/multi_seed.json`, the
   archived release stays as archived, and runs stay deterministic. The English file is the reference when they differ.
2. `CODE_OF_CONDUCT.md` is the Contributor Covenant 2.1 (CC BY 4.0), official text in English, Portuguese (Brazil),
   Spanish and Italian. There is no official Hebrew text: the Hebrew edition is a translation of the English text, read
   by a second model, and the English text is the binding one. A conduct report goes through the private report form
   named in `SECURITY.md`, with "Conduct report" in the title; no e-mail address is published.
3. `SECURITY.md` names the private report link and the response times (14 days to acknowledge, 30 to decide, 90 to disclose).
4. Issue forms ask for what a maintainer needs (a correction form; blank issues are off) and the pull-request template
   lists this repository's checks.
5. `scorecard.yml` publishes the OpenSSF Scorecard result; `codeql.yml` runs CodeQL (Python and the workflows) as a
   workflow, not as the repository's default setup, so Scorecard counts it; `dependabot.yml` proposes monthly updates for
   Actions and pip. Every action in the workflows is pinned to a full commit SHA, the token is read-only and checkouts do
   not persist credentials.
6. `CITATION.cff`, `codemeta.json` and `.zenodo.json` agree. The citation points to the concept DOI
   (10.5281/zenodo.19244058, always the latest version) and lists the archived v1.0.0 version DOI
   (10.5281/zenodo.19244059) as an identifier; `.zenodo.json` records it as the previous version and carries no `doi`
   field, so a new release creates a new version of the same concept.

## Alternatives considered

- A published e-mail address as the contact method: rejected, it exposes personal data and adds nothing the private form lacks.
- Waiting for an official Hebrew text: rejected, the other four languages would stay ahead of it indefinitely.
- GitHub's CodeQL "default setup": rejected, Scorecard does not score it without a merged pull request.
- Requiring a second reviewer: rejected, there is one maintainer; faking approval would misstate the review process.
- Hash-pinning every `pip install` in the CI: deferred; the CI installs from `requirements.txt` with `ruff` pinned, and a
  hash lock per Python version needs a test on the runner's platform, so it is a separate change.

## Consequences

- Scorecard checks that stay low by structure are stated, not hidden: Code-Review and Contributors (one maintainer),
  Fuzzing, Maintained (age of the repository) and Branch-Protection above the single-maintainer tier. Pinned-Dependencies
  stays below the maximum until pip installs are pinned by hash.
- The default branch is protected by a ruleset applied after the merge; every later change reaches it through a pull
  request that passes CI.
- The four translations have to follow the English files; a change to a `CONTRIBUTING` file updates them in the same pull request.
