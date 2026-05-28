<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Developer Guide

## Prerequisites

- [Nix](https://nixos.org/download.html) (with flakes enabled)
- [Git](https://git-scm.com/)
- [QGIS](https://qgis.org/) 3.28+ (for manual testing)

## Getting Started

```bash
# Clone the repository
git clone git@github.com:kartoza/kartoza-world-qgis.git
cd kartoza-world-qgis

# Enter the reproducible development environment
nix develop

# Install pre-commit hooks
pre-commit install

# Verify everything works
nix run .#test
nix run .#lint
```

## Development Commands

All commands are available via `nix run`:

| Command | Purpose |
|---------|---------|
| `nix run .#test` | Run pytest test suite |
| `nix run .#lint` | Run ruff, black, and isort checks |
| `nix run .#format` | Auto-format code with ruff, black, and isort |
| `nix run .#package` | Build the plugin ZIP archive |
| `nix run .#install` | Install the plugin to your local QGIS |
| `nix run .#docs` | Build mkdocs documentation |

## Neovim Integration

The project includes `.exrc` and `.nvim.lua` for Neovim users. All shortcuts
are under `<leader>p`:

| Shortcut | Action |
|----------|--------|
| `<leader>pt` | Run tests |
| `<leader>pl` | Run linters |
| `<leader>pf` | Format code |
| `<leader>pb` | Build plugin ZIP |
| `<leader>pi` | Install to QGIS |
| `<leader>pd` | Build docs |
| `<leader>pq` | Launch QGIS |

## Project Structure

```
kartoza-world-qgis/
  kartoza_world/             # Plugin package (installed to QGIS)
    __init__.py              # classFactory entry point
    plugin.py                # KartozaWorldPlugin - menu, fetch, apply
    styles.py                # Style catalogue, URLs, constants
    metadata.txt             # QGIS plugin metadata
    icons/                   # Plugin icons
  tests/                     # Test suite
    test_styles.py           # Style definition tests
    test_plugin.py           # URL resolution tests
  docs/                      # MkDocs documentation source
  .github/                   # GitHub config
    workflows/               # CI, release, and docs workflows
    ISSUE_TEMPLATE/          # Bug report and feature request templates
    FUNDING.yml              # GitHub Sponsors
    pull_request_template.md # PR template
  .reuse/dep5                # REUSE license annotations
  LICENSES/                  # License texts
  flake.nix                  # Nix development environment
  pyproject.toml             # Python project config
  mkdocs.yml                 # Documentation config
  .pre-commit-config.yaml    # Pre-commit hook config
  .tailor.yml                # wimpysworld/tailor config
```

## Coding Standards

### Python Style

- **Formatter**: ruff + black (line length 88)
- **Imports**: isort with black profile
- **Docstrings**: Google style, enforced by pydocstyle
- **Naming**: PEP 8 (except QGIS `classFactory`)
- **Security**: No issues flagged by bandit

### License Headers

Every source file must include SPDX headers:

```python
# SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com>
# SPDX-License-Identifier: GPL-3.0-or-later
```

Non-code files are covered by `.reuse/dep5`.

### Pre-commit Hooks

The following hooks run on every commit:

- ruff (lint + format)
- isort
- codespell
- trailing whitespace, EOF fixer, YAML check
- large file check, merge conflict check, private key detection
- pydocstyle (Google convention)
- REUSE compliance
- bandit security check
- yamllint

## Adding a New Style

1. Add the `(slug, "Display Name")` tuple to `STYLES` in `kartoza_world/styles.py`
2. Update the test count in `tests/test_styles.py::test_styles_count`
3. Update `SPECIFICATION.md` FR-2
4. Update `docs/style-gallery.md`
5. Run `nix run .#test && nix run .#lint`

## Release Process

1. Update `version` in `kartoza_world/metadata.txt` and `pyproject.toml`
2. Commit: `git commit -m "Bump version to X.Y.Z"`
3. Tag: `git tag vX.Y.Z`
4. Push: `git push && git push --tags`
5. The release workflow builds the ZIP, generates an SBOM, and creates a
   GitHub Release with both attached

---

Made with love by [Kartoza](https://kartoza.com) |
[Donate!](https://github.com/sponsors/kartoza) |
[GitHub](https://github.com/kartoza/kartoza-world-qgis)
