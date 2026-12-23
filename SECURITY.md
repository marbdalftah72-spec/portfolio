# Security Policy

## Reporting a vulnerability

Please do not publish vulnerability details, credentials, or private data in a public issue.

Use GitHub private vulnerability reporting for this repository when it is available (Security tab). If that option is not available, open a minimal public issue asking for a private contact route, without including exploit details or sensitive data.

## What to include in a private report

- The affected file, feature, or version.
- Steps to reproduce the issue.
- The expected and actual behaviour.
- Any suggested fix, if you have one.

## Scope

This policy covers the code and documentation in this repository. Reports about third-party services should go to those services directly.

## Supported versions

![GitHub](https://img.shields.io/badge/GitHub-Security-181717?logo=github&logoColor=white) ![Dependabot](https://img.shields.io/badge/Dependabot-enabled-025E8C?logo=dependabot&logoColor=white)

Only the current `main` branch is supported: it is what GitHub Pages
publishes as the live portfolio site, so security fixes land there.
Older snapshots, forks, and downloaded copies do not receive fixes —
please update to the latest `main` before reporting an issue.

## Dependency updates

This is a static site with no bundler and no package manifest
(no `package.json`, `requirements.txt`, or `Gemfile`), so there are
currently no application dependencies to patch. Dependency automation
is prepared in [`.github/dependabot.yml`](.github/dependabot.yml):
Dependabot checks the GitHub Actions ecosystem weekly, and a matching
ecosystem entry is added there whenever a real manifest joins the
repository. Dependabot security updates for any future manifest should
also be switched on in the repository Settings under
"Code security and analysis".

## Secrets

Never commit credentials, tokens, private keys, or personal data to
this repository — including in issues, pull requests, and screenshots.
If a secret is ever exposed here, treat it as compromised: revoke and
rotate it first, then report the exposure privately as described above
so the history can be cleaned up.
