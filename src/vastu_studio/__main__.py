"""CLI launcher for VastuTool Studio with automatic free-port fallback."""

from __future__ import annotations

import argparse
import socket
import sys
import threading
import webbrowser
from typing import Sequence

import uvicorn


def find_available_port(host: str, preferred_port: int, max_attempts: int = 21) -> int:
    """Return preferred_port if bindable, otherwise the first free port in range."""
    for offset in range(max_attempts):
        candidate = preferred_port + offset
        if candidate > 65535:
            break
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 0)
            try:
                sock.bind((host, candidate))
                return candidate
            except OSError:
                continue
    raise RuntimeError(
        f"No free port found on {host} in range {preferred_port}..{preferred_port + max_attempts - 1}"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vastu_studio",
        description="Launch the local offline VastuTool Studio & FastAPI server.",
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default 127.0.0.1).")
    parser.add_argument("--port", type=int, default=8000, help="Preferred bind port (default 8000).")
    parser.add_argument(
        "--strict-port",
        action="store_true",
        help="Fail instead of falling back to the next free port when --port is busy.",
    )
    parser.add_argument("--open", action="store_true", help="Open the studio in the default browser.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.strict_port:
            port = find_available_port(args.host, args.port, max_attempts=1)
        else:
            port = find_available_port(args.host, args.port, max_attempts=21)
    except RuntimeError as exc:
        sys.stderr.write(f"ERROR: Port {args.port} is busy on {args.host}. {exc}\n")
        return 1

    url = f"http://{args.host}:{port}/"
    if port != args.port:
        sys.stdout.write(f"Port {args.port} is busy; launching Vastu Studio on {url}\n")
    else:
        sys.stdout.write(f"Launching Vastu Studio on {url}\n")
    sys.stdout.flush()

    if args.open:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    uvicorn.run("vastu_studio.api:app", host=args.host, port=port, log_level="info", ws="none")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
