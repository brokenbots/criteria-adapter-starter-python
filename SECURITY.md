# Security

## Reporting a vulnerability

Please report security issues privately via GitHub's **"Report a vulnerability"**
flow (Security → Advisories) on this repository, or email security@brokenbots.net.
Do not open a public issue for an undisclosed vulnerability.

## Supply-chain controls

Adapters built from this starter ship as a **signed, multi-platform OCI artifact**
(`linux/amd64`, `linux/arm64`, `darwin/arm64`), keyless-signed via Sigstore and
published by [`brokenbots/publish-adapter`](https://github.com/brokenbots/publish-adapter).
Because Nuitka cannot cross-compile, each platform is built on its own native
runner (see `.github/workflows/publish.yml`).

Dependency hygiene is enforced in CI and documented in
[docs/dependency-policy.md](docs/dependency-policy.md):

- **`osv-scan`** — osv-scanner (pinned) runs on every PR/push as a **blocking**
  gate (scans `uv.lock`); no shipping known vulnerabilities. Exceptions are
  documented + dated in [`osv-scanner.toml`](osv-scanner.toml).
- **`deps-report`** — non-blocking freshness report (`uv pip list --outdated`).
- **7-day cooldown** on new releases (security fixes exempt); no automated update
  bot (small dependency surface — see the policy).

Reproduce the gate locally with `make vuln-scan` (requires osv-scanner on PATH).
