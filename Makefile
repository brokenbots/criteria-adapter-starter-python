# Build a single-binary adapter with Nuitka.
.PHONY: build emit-manifest clean

OUT ?= out/adapter

build:
	mkdir -p out
	uv run python -m nuitka --onefile --standalone \
		--output-filename=adapter --output-dir=out main.py

emit-manifest:
	uv run python main.py --emit-manifest

clean:
	rm -rf out *.build *.dist
