# Build a single-binary adapter with Nuitka.
.PHONY: build emit-manifest clean publish

OUT ?= out/adapter

build:
	mkdir -p out
	uv run python -m nuitka --onefile --standalone \
		--output-filename=adapter --output-dir=out main.py

emit-manifest:
	uv run python main.py --emit-manifest

clean:
	rm -rf out *.build *.dist

# --- Publishing ---------------------------------------------------------------
# Publish the built adapter as an OCI artifact via the criteria CLI, mirroring
# .github/workflows/publish.yml for users not on GitHub Actions. Requires the
# `criteria` CLI on PATH (https://github.com/brokenbots/criteria).
#
#   make publish REGISTRY=ghcr.io/you/your-adapter:0.1.0
#
# Local runs publish UNSIGNED by default. Set SIGN_KEY=/path/to/cosign.key for
# explicit-key cosign signing. CI signs keyless via Sigstore — see
# .github/workflows/publish.yml and .gitlab-ci.yml.example.
REGISTRY ?= ghcr.io/$(USER)/criteria-adapter-starter-python:dev
CRITERIA ?= criteria
SIGN_KEY  ?=

publish: build
	$(CRITERIA) adapter publish out/adapter --registry "$(REGISTRY)" \
		$(if $(SIGN_KEY),--sign-key "$(SIGN_KEY)",)

# --- Dependency freshness -------------------------------------------------------
.PHONY: deps-outdated
deps-outdated: ## Report outdated dependencies (uv pip list --outdated). Mirrors the CI deps-report job.
	uv pip list --outdated

# --- Testing --------------------------------------------------------------------
.PHONY: test
test: ## Run the test suite (pytest). Requires `uv sync` first.
	uv run pytest -q

# --- Security (WS49) ----------------------------------------------------------
.PHONY: vuln-scan
vuln-scan: ## Scan for known vulnerabilities (osv-scanner; reads uv.lock). Requires osv-scanner on PATH.
	osv-scanner scan source --config=osv-scanner.toml --lockfile=uv.lock
