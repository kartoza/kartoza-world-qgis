<!-- SPDX-FileCopyrightText: 2026 Kartoza (Pty) Ltd <info@kartoza.com> -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability in the Kartoza World QGIS Plugin,
please report it responsibly.

**Do NOT open a public issue for security vulnerabilities.**

Instead, please email **info@kartoza.com** with:

- A description of the vulnerability
- Steps to reproduce the issue
- The potential impact
- Any suggested fixes (if applicable)

We will acknowledge receipt within 48 hours and aim to provide a fix within
7 days for critical issues.

## Security Measures

This project employs the following security practices:

- **Bandit**: Static security analysis of Python code
- **Bearer**: Security audit in CI pipeline
- **CVE scanning**: Dependency vulnerability checks via Trivy
- **SBOM generation**: Software Bill of Materials for supply chain transparency
- **License audit**: Ensures all dependencies have compatible licenses
- **REUSE compliance**: All files have clear copyright and license information
- **Signed commits**: Maintainers use GPG-signed commits
- **Branch protection**: The `main` branch requires PR reviews and passing CI
