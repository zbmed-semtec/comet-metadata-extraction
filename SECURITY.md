# Security Policy

CoMET-RS runs locally and reads repository metadata. PAT tokens and LLM API keys are optional values you provide for a run. The tool uses them for that request and **does not store them**. Report suspected vulnerabilities in this project privately.

## Reporting a vulnerability

Write to Lukas Hassel at [hassel@zbmed.de](mailto:hassel@zbmed.de) or Akhilan Ashokan at [ashokan@zbmed.de](mailto:ashokan@zbmed.de).

If the report is about that contact, or you receive no reply, write to Leyla Jael Castro at [ljgarcia@zbmed.org](mailto:ljgarcia@zbmed.org).

These are the same contacts as in the [Code of Conduct](CODE_OF_CONDUCT.md). Keep the report out of public issues, pull requests, and discussions until the maintainers say it is fixed or declined.

## What to include

- The version (`comet-rs` on PyPI) or the git commit you tested.
- The endpoint, CLI command, or file involved.
- What an attacker can do, and who is affected.
- Steps to reproduce, including configuration that matters (`CORS_ORIGINS`, Docker or a manual install, and whether you set a token for that run). Leave real tokens, `.env` files, and private repository contents out of the report. A redacted example is enough.

## What happens next

Maintainers acknowledge a report within 7 days and send a follow-up within 30 days with a fix, a planned fix, or a reason the report is declined. Fixes ship in a release or on the default branch before any public write-up. Reporters are credited in the release notes when they want to be named.

## Supported versions

| Version | Security fixes |
| --- | --- |
| Latest release on [PyPI](https://pypi.org/project/comet-rs/) | Yes |
| Default branch of this repository | Yes |
| Older releases | No |

## Scope

In scope: the backend API, the `comet-rs` CLI and library, the `comet-rs` package on PyPI, the Docker setup in this repository, and the GitHub workflows that publishes it.

Out of scope: vulnerabilities in GitHub, GitLab, Codeberg, or an LLM provider, except where CoMET-RS mishandles a value you supplied for that run, or mishandles their responses. The legacy frontend under `frontend-migration/` is discontinued. Reports about it are accepted when they affect the setup of this repository.
