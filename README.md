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
| [`Makefile`](Makefile) | `make build` (Nuitka) / `make emit-manifest` |
| [`.github/workflows/publish.yml`](.github/workflows/publish.yml) | Tag → build → sign → push (artifact-only) |
| [`Dockerfile`](Dockerfile) | Commented; uncomment to also publish a runnable image |
| [`examples/remote/`](examples/remote/) | k8s / docker-compose / systemd manifests for remote (phone-home) mode |

## Running remotely

To run the adapter remotely instead of letting the host launch it, use
`serve_remote(service, opts)` and deploy with one of the manifests in
[`examples/remote/`](examples/remote/). See the
[SDK README](https://github.com/brokenbots/criteria-python-adapter-sdk#running-as-a-remote-adapter)
for the full `serve_remote` API.

## License

MIT
