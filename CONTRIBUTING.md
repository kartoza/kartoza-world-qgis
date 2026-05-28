<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Contributing to Kartoza World QGIS Plugin

Thank you for your interest in contributing! This document provides guidelines
and information about contributing to the Kartoza World QGIS Plugin.

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).
By participating, you are expected to uphold this code.

## How to Contribute

### Reporting Bugs

- Check [existing issues](https://github.com/kartoza/kartoza-world-qgis/issues) first
- Use the [bug report template](https://github.com/kartoza/kartoza-world-qgis/issues/new?template=bug_report.md)
- Include your QGIS version, OS, and steps to reproduce

### Suggesting Features

- Use the [feature request template](https://github.com/kartoza/kartoza-world-qgis/issues/new?template=feature_request.md)
- Explain the use case and expected behaviour

### Submitting Changes

1. Fork the repository
2. Create a feature branch from `main`
3. Enter the development environment: `nix develop`
4. Install pre-commit hooks: `pre-commit install`
5. Make your changes
6. Ensure all checks pass: `nix run .#lint && nix run .#test`
7. Commit with a clear message
8. Open a pull request against `main`

## Development Setup

```bash
# Clone your fork
git clone git@github.com:YOUR_USERNAME/kartoza-world-qgis.git
cd kartoza-world-qgis

# Enter the Nix development environment
nix develop

# Install pre-commit hooks
pre-commit install

# Run tests
nix run .#test

# Run linters
nix run .#lint

# Format code
nix run .#format
```

## Coding Standards

- **Python**: Follow PEP 8, enforced by ruff and black
- **Docstrings**: Google style, checked by pydocstyle
- **Imports**: Sorted by isort with black profile
- **License**: All source files must have SPDX headers (REUSE compliant)
- **Security**: No known vulnerabilities (checked by bandit)

## Pull Request Process

1. PRs must pass all CI checks (lint, test, security, REUSE, SBOM)
2. PRs require at least one approving review
3. Squash merging is preferred
4. Reference related issues using `Fixes #123` syntax

## License

By contributing, you agree that your contributions will be licensed under the
GPL-3.0-or-later license.

---

Made with love by [Kartoza](https://kartoza.com) | [Donate!](https://github.com/sponsors/kartoza) | [GitHub](https://github.com/kartoza/kartoza-world-qgis)
