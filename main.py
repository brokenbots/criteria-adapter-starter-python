"""A starter Criteria adapter in Python.

Edit the config and `_run` below to build your own adapter. `serve()` handles
the go-plugin handshake and the adapter RPCs; it also supports --emit-manifest
for the publish pipeline.

To run this adapter remotely (phone-home) instead, use `serve_remote()` — see
examples/remote/ and the SDK README.
"""

import sys

from criteria_adapter_sdk import serve


def main() -> int:
    # serve() is synchronous: it runs the go-plugin handshake + RPC loop (driving
    # the async handlers internally) and returns a process exit code. It also
    # handles --emit-manifest for the publish pipeline.
    return serve(
        {
            "name": "my-adapter",
            "version": "0.1.0",
            "description": "A starter Criteria adapter",
            "source_url": "https://github.com/your-org/your-adapter",
            "execute": lambda req, sender: _run(req, sender),
        }
    )


async def _run(req, sender) -> None:
    name = req.input.get("name", "world") if req.input else "world"
    greeting = f"Hello, {name}!"
    await sender.log("stdout", greeting + "\n")
    await sender.result("greet", {"greeting": greeting})


if __name__ == "__main__":
    sys.exit(main())
