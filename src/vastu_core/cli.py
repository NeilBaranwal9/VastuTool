"""Offline CLI entrypoint for vastu_core (audit, validate, presets)."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Sequence

from .config import list_presets, resolve_config
from .engine import run_audit
from .validation import SchemaValidationError, validate_property_input


def _load_json(path_str: str) -> dict:
    return json.loads(pathlib.Path(path_str).read_text(encoding="utf-8"))


def _dump_json(data: dict) -> str:
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _cmd_audit(args: argparse.Namespace) -> int:
    prop = _load_json(args.input)
    cfg = _load_json(args.config) if args.config else None
    report = run_audit(prop, cfg, preset=args.preset)
    rendered = _dump_json(report)
    if args.output:
        out_path = pathlib.Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(rendered)
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    prop = _load_json(args.input)
    validate_property_input(prop)
    if args.config:
        resolve_config(_load_json(args.config))
    sys.stdout.write("VALID\n")
    return 0


def _cmd_presets(_args: argparse.Namespace) -> int:
    sys.stdout.write(_dump_json(list_presets()))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vastu_core", description="Offline deterministic Vastu audit CLI.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Run a deterministic audit on a property_input JSON file.")
    p_audit.add_argument("--input", required=True, help="Path to property_input JSON file.")
    p_audit.add_argument("--config", default=None, help="Optional path to engine_config JSON file.")
    p_audit.add_argument("--preset", default=None, help="Optional named preset override.")
    p_audit.add_argument("--output", default=None, help="Optional output path for AuditReport JSON.")
    p_audit.set_defaults(func=_cmd_audit)

    p_val = sub.add_parser("validate", help="Validate property_input (and optional engine_config) JSON.")
    p_val.add_argument("--input", required=True, help="Path to property_input JSON file.")
    p_val.add_argument("--config", default=None, help="Optional path to engine_config JSON file.")
    p_val.set_defaults(func=_cmd_validate)

    p_pre = sub.add_parser("presets", help="List all resolved EngineConfig presets.")
    p_pre.set_defaults(func=_cmd_presets)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (SchemaValidationError, ValueError, FileNotFoundError) as exc:
        sys.stderr.write(f"ERROR: {exc}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
