<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Kartoza World QGIS Plugin -- Package Architecture

## Plugin Package: `kartoza_world/`

| File | Description |
|------|-------------|
| `__init__.py` | Plugin entry point; exports `classFactory()` for QGIS plugin loading |
| `plugin.py` | `KartozaWorldPlugin` -- main plugin class handling menu creation, async style fetching, and vector tile layer creation |
| `styles.py` | Style catalogue: base URLs, tile endpoint, 21 style slug/name tuples, and `style_url()` helper |
| `metadata.txt` | QGIS plugin metadata (name, version, description, author, etc.) |
| `icons/` | Plugin icon assets |

## Test Package: `tests/`

| File | Description |
|------|-------------|
| `test_styles.py` | Tests for style definitions (count, URL format, uniqueness, HTTPS, PBF) |
| `test_plugin.py` | Tests for URL resolution logic (relative to absolute, empty dict, absolute unchanged) |

## Documentation: `docs/`

| File | Description |
|------|-------------|
| `index.md` | Landing page with overview, quick start, and feature highlights |
| `elevator-view.md` | Executive summary with sequence diagram and key metrics |
| `user-guide.md` | Installation, usage, and troubleshooting |
| `style-gallery.md` | Descriptions of all 21 map styles organised by category |
| `admin-guide.md` | Deployment, network requirements, proxy config, bulk install |
| `developer-guide.md` | Development setup, project structure, coding standards, release process |
| `contributing.md` | How to contribute: bugs, features, docs, code |
| `architecture.md` | Component and sequence diagrams, module responsibilities, design decisions |

## CI/CD: `.github/workflows/`

| File | Description |
|------|-------------|
| `ci.yml` | Main CI: lint, test, REUSE, bandit, Bearer, Trivy CVE, SBOM, license audit, PR artifacts |
| `release.yml` | Release: build ZIP, generate SBOM, create GitHub Release on tag push |
| `docs.yml` | Documentation: build mkdocs and deploy to GitHub Pages |

## Community Health Files

| File | Description |
|------|-------------|
| `CONTRIBUTING.md` | Contribution guidelines |
| `CODE_OF_CONDUCT.md` | Contributor Covenant v2.1 |
| `SECURITY.md` | Security policy and vulnerability reporting |
| `SUPPORT.md` | Support channels and commercial support |
| `.github/FUNDING.yml` | GitHub Sponsors configuration |
| `.github/pull_request_template.md` | PR template with checklist |
| `.github/ISSUE_TEMPLATE/bug_report.md` | Bug report issue template |
| `.github/ISSUE_TEMPLATE/feature_request.md` | Feature request issue template |

## Configuration Files

| File | Description |
|------|-------------|
| `flake.nix` | Nix development environment and `nix run` commands |
| `pyproject.toml` | Python project config, ruff/isort/bandit/pytest settings |
| `mkdocs.yml` | MkDocs Material documentation configuration |
| `.pre-commit-config.yaml` | Pre-commit hooks (ruff, isort, codespell, pydocstyle, REUSE, bandit, yamllint) |
| `.tailor.yml` | wimpysworld/tailor repository governance configuration |
| `.reuse/dep5` | REUSE license annotations for non-source files |
| `LICENSES/GPL-3.0-or-later.txt` | License text |
| `.exrc` | Neovim which-key shortcuts |
| `.nvim.lua` | Neovim project-specific configuration |

## Development Tools (via `flake.nix`)

| Tool | Purpose |
|------|---------|
| `qgis` | Target application |
| `pytest` | Test runner |
| `ruff` | Linter and formatter |
| `black` | Code formatter |
| `isort` | Import sorter |
| `pre-commit` | Git hook manager |
| `mkdocs` | Documentation builder |
| `gh` | GitHub CLI for repo management |
| `zip` | Plugin packaging |
