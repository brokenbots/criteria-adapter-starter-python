"""Tests for the starter adapter.

Covers the template's `execute` logic (`main._run`) and the manifest
emission feed of the publish pipeline (`python main.py --emit-manifest`).
Run with `make test` (wraps `uv run pytest -q`).
"""

import subprocess
import sys
from pathlib import Path

import main
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]


class _StubSender:
    def __init__(self):
        self.logs = []
        self.results = []

    async def log(self, level, message):
        self.logs.append((level, message))

    async def result(self, name, output):
        self.results.append((name, output))


class _StubRequest:
    def __init__(self, input):
        self.input = input


async def _execute(input_data):
    sender = _StubSender()
    await main._run(_StubRequest(input_data), sender)
    return sender


async def test_execute_greets_default_name():
    sender = await _execute(None)
    assert sender.results == [("greet", {"greeting": "Hello, world!"})]
    assert sender.logs == [("stdout", "Hello, world!\n")]


async def test_execute_greets_name_from_input():
    sender = await _execute({"name": "criteria"})
    assert sender.results == [("greet", {"greeting": "Hello, criteria!"})]
    assert sender.logs == [("stdout", "Hello, criteria!\n")]


async def test_execute_empty_input_uses_default():
    sender = await _execute({})
    assert sender.results == [("greet", {"greeting": "Hello, world!"})]


def test_emit_manifest_reports_adapter_identity():
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "main.py"), "--emit-manifest"],
        capture_output=True,
        text=True,
        check=True,
        cwd=REPO_ROOT,
    )
    manifest = yaml.safe_load(proc.stdout)
    assert manifest["api_version"] == "criteria.dev/v2"
    assert manifest["kind"] == "Adapter"
    assert manifest["metadata"]["name"] == "my-adapter"
    assert manifest["metadata"]["version"] == "0.1.0"
    assert manifest["spec"]["source_url"] == "https://github.com/your-org/your-adapter"
