<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Contributing

Thank you for your interest in contributing to the Kartoza World QGIS Plugin!

## Code of Conduct

This project follows the
[Contributor Covenant Code of Conduct](https://github.com/kartoza/kartoza-world-qgis/blob/main/CODE_OF_CONDUCT.md).
By participating, you are expected to uphold this code.

## Ways to Contribute

### Report Bugs

- Check [existing issues](https://github.com/kartoza/kartoza-world-qgis/issues) first
- Use the [bug report template](https://github.com/kartoza/kartoza-world-qgis/issues/new?template=bug_report.md)
- Include QGIS version, OS, and steps to reproduce

### Suggest Features

- Use the [feature request template](https://github.com/kartoza/kartoza-world-qgis/issues/new?template=feature_request.md)
- Explain the use case and expected behaviour

### Improve Documentation

- Documentation lives in the `docs/` directory
- Built with MkDocs Material
- Preview locally: `nix run .#docs`

### Submit Code

1. **Fork** the repository
2. **Clone** your fork and enter the dev environment:
   ```bash
   git clone git@github.com:YOUR_USERNAME/kartoza-world-qgis.git
   cd kartoza-world-qgis
   nix develop
   pre-commit install
   ```
3. **Branch** from `main`:
   ```bash
   git checkout -b feature/your-feature
   ```
4. **Make your changes** following the coding standards
5. **Test and lint**:
   ```bash
   nix run .#test
   nix run .#lint
   ```
6. **Commit** with a clear message
7. **Push** and open a pull request

## Coding Standards

- Python: PEP 8, enforced by ruff and black
- Docstrings: Google style
- Imports: sorted by isort (black profile)
- License: SPDX headers on all source files
- Security: clean bandit scan

## Pull Request Checklist

- [ ] Code follows project coding standards
- [ ] All files have SPDX license headers
- [ ] Google-style docstrings added/updated
- [ ] Tests added/updated and passing
- [ ] Documentation updated if behaviour changed
- [ ] SPECIFICATION.md updated if behaviour changed
- [ ] Pre-commit hooks pass locally
- [ ] PR references related issues with `Fixes #123`

## Review Process

1. All PRs must pass CI (lint, test, security, REUSE, SBOM)
2. At least one maintainer review is required
3. Squash merging is preferred
4. The `main` branch is protected

## License

By contributing, you agree that your contributions will be licensed under
GPL-3.0-or-later.

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
