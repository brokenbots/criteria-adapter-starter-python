# criteria-adapter-starter-python

A starter template for building a [Criteria](https://github.com/brokenbots/criteria)
adapter in Python using the
[`criteria-adapter-sdk`](https://github.com/brokenbots/criteria-python-adapter-sdk)
package.

> **Use this template** (green button on GitHub) or
> `gh repo create my-adapter --template brokenbots/criteria-adapter-starter-python`.

## Quickstart

```bash
# 1. Clone your new repo, then sync deps.
uv sync

# 2. Edit main.py — change the name, schemas, and execute logic.

# 3. Inspect the generated manifest.
make emit-manifest

# 4. Build the single-binary adapter (Nuitka).
make build               # -> out/adapter

# 5. Publish: push a tag. The publish workflow builds, signs, and pushes an
#    OCI artifact to GHCR under your org.
git tag v0.1.0 && git push origin v0.1.0
```

The published adapter can then be pulled by a workflow:
`criteria adapter pull ghcr.io/<your-org>/<repo>:0.1.0`.

## What's in here

| Path | Purpose |
|------|---------|
| [`main.py`](main.py) | Entrypoint + adapter config and `execute` logic |
| [`Makefile`](Makefile) | `make build` (Nuitka) / `make test` / `make emit-manifest` / `make deps-outdated` / `make publish` |
| [`.github/workflows/publish.yml`](.github/workflows/publish.yml) | Tag → build → keyless-sign → push (GitHub Actions) |
| [`.gitlab-ci.yml.example`](.gitlab-ci.yml.example) | Same flow for GitLab CI (copy to `.gitlab-ci.yml`) |
| [`Dockerfile`](Dockerfile) | Commented; uncomment to also publish a runnable image |
| [`examples/remote/`](examples/remote/) | k8s / docker-compose / systemd manifests for remote (phone-home) mode |
| [`tests/test_main.py`](tests/test_main.py) | Adapter test suite (`make test`) |

## Publishing

Three equivalent paths produce the same signed OCI artifact:

- **GitHub Actions** — push a `v*` tag; [`publish.yml`](.github/workflows/publish.yml)
  builds, **keyless-signs** (Sigstore, via the job's OIDC identity), and pushes.
- **GitLab CI** — copy [`.gitlab-ci.yml.example`](.gitlab-ci.yml.example) to
  `.gitlab-ci.yml`; it does the same, signing keyless via GitLab's `id_tokens`.
- **Local / other CI** — `make publish REGISTRY=ghcr.io/you/your-adapter:0.1.0`.
  Requires the [`criteria`](https://github.com/brokenbots/criteria) CLI on PATH.
  Publishes unsigned by default; set `SIGN_KEY=/path/to/cosign.key` for
  explicit-key signing (interactive keyless is a CI-only path).

To also ship a runnable container image (for `environment.runtime = "docker"`),
build and push it from your own CI (its `Dockerfile`), then record it: add
`image: ghcr.io/you/your-adapter:0.1.0-image` to the action, or
`criteria adapter publish … --image <ref>` locally.

## Running remotely

To run the adapter remotely instead of letting the host launch it, use
`serve_remote(service, opts)` and deploy with one of the manifests in
[`examples/remote/`](examples/remote/). See the
[SDK README](https://github.com/brokenbots/criteria-python-adapter-sdk#running-as-a-remote-adapter)
for the full `serve_remote` API.

## License

MIT

## Security & dependencies

This starter ships the supply-chain baseline every Criteria adapter is expected
to carry — see [SECURITY.md](SECURITY.md) and
[docs/dependency-policy.md](docs/dependency-policy.md). CI (`ci.yml`) runs a
**blocking** osv-scanner gate (over `uv.lock`) plus a non-blocking freshness
report; `publish.yml` builds each platform on its own native runner (Nuitka can't
cross-compile) and publishes one multi-platform signed OCI artifact.

```bash
make vuln-scan            # osv-scanner — known-vulnerability gate (WS49)
uv pip list --outdated    # freshness report (WS50)
```

> The SDK is installed from its GitHub repo via `[tool.uv.sources]` (it is not on
> PyPI yet). Switch to a PyPI constraint once the SDK is published.
