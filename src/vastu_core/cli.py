"""Offline CLI entrypoint for vastu_core (audit, validate, presets, ayadi, compare, what-if)."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any, Sequence

from .ayadi import compute_ayadi_shadvarga, compute_navapadartha
from .compare import compare_profiles
from .config import list_presets, resolve_config
from .engine import run_audit
from .simulator import run_what_if
from .validation import SchemaValidationError, validate_property_input


def _load_json(path_str: str) -> Any:
    return json.loads(pathlib.Path(path_str).read_text(encoding="utf-8"))


def _dump_json(data: Any) -> str:
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _emit_output(data: Any, output_path: str | None) -> int:
    rendered = _dump_json(data)
    if output_path:
        p = pathlib.Path(output_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(rendered, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(rendered)
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    prop = _load_json(args.input)
    cfg = _load_json(args.config) if args.config else None
    return _emit_output(run_audit(prop, cfg, preset=args.preset), args.output)


def _cmd_validate(args: argparse.Namespace) -> int:
    validate_property_input(_load_json(args.input))
    if args.config:
        resolve_config(_load_json(args.config))
    sys.stdout.write("VALID\n")
    return 0


def _cmd_presets(_args: argparse.Namespace) -> int:
    return _emit_output(list_presets(), None)


def _cmd_ayadi(args: argparse.Namespace) -> int:
    cfg = {
        "hasta_standard": args.hasta_standard,
        "custom_hasta_cm": args.custom_hasta_cm,
        "ayadi_c_parameter": args.c_param,
        "vkp_aay_formula_mode": args.aay_mode,
    }
    method = str(args.method).lower()
    if method == "navapadartha":
        res = compute_navapadartha(float(args.length), float(args.width), str(args.unit).upper(), cfg)
    elif method == "both":
        sh = compute_ayadi_shadvarga(
            float(args.length), float(args.width), str(args.unit).upper(), cfg,
            height=float(args.height) if args.height is not None else None,
            thickness=float(args.thickness) if args.thickness is not None else None,
        )
        np_cfg = {**cfg, "hasta_standard": args.hasta_standard if args.hasta_standard != "ACHARYA_18IN" else "VKP_24IN"}
        np_res = compute_navapadartha(float(args.length), float(args.width), str(args.unit).upper(), np_cfg)
        res = {"shadvarga": sh, "navapadartha": np_res}
    else:
        res = compute_ayadi_shadvarga(
            float(args.length), float(args.width), str(args.unit).upper(), cfg,
            height=float(args.height) if args.height is not None else None,
            thickness=float(args.thickness) if args.thickness is not None else None,
        )
    return _emit_output(res, args.output)


def _cmd_compare(args: argparse.Namespace) -> int:
    prop = _load_json(args.input)
    return _emit_output(compare_profiles(prop, args.presets), args.output)


def _cmd_what_if(args: argparse.Namespace) -> int:
    prop = _load_json(args.input)
    mut_raw = _load_json(args.mutations)
    mutations = mut_raw["mutations"] if isinstance(mut_raw, dict) and "mutations" in mut_raw else mut_raw
    cfg = _load_json(args.config) if args.config else None
    return _emit_output(run_what_if(prop, mutations, cfg, preset=args.preset), args.output)


def _add_ayadi_subparser(sub: argparse._SubParsersAction) -> None:
    p_ay = sub.add_parser("ayadi", help="Compute Ayadi Shadvarga & Vayas from building dimensions.")
    p_ay.add_argument("--length", type=float, required=True)
    p_ay.add_argument("--width", type=float, required=True)
    p_ay.add_argument("--unit", default="FEET")
    p_ay.add_argument("--hasta-standard", default="ACHARYA_18IN")
    p_ay.add_argument("--custom-hasta-cm", type=float, default=None)
    p_ay.add_argument("--c-param", default="CIRCUMFERENCE")
    p_ay.add_argument("--height", type=float, default=None)
    p_ay.add_argument("--thickness", type=float, default=None)
    p_ay.add_argument("--method", choices=["shadvarga", "navapadartha", "both"], default="shadvarga")
    p_ay.add_argument("--aay-mode", choices=["PIND_TIMES_9_MOD_8", "PIND_MOD_8"], default="PIND_TIMES_9_MOD_8")
    p_ay.add_argument("--output", default=None)
    p_ay.set_defaults(func=_cmd_ayadi)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vastu_core", description="Offline deterministic Vastu audit CLI.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_audit = sub.add_parser("audit", help="Run a deterministic audit on a property_input JSON file.")
    for flag in ("--input",):
        p_audit.add_argument(flag, required=True)
    for flag in ("--config", "--preset", "--output"):
        p_audit.add_argument(flag, default=None)
    p_audit.set_defaults(func=_cmd_audit)
    p_val = sub.add_parser("validate", help="Validate property_input (and optional engine_config) JSON.")
    p_val.add_argument("--input", required=True)
    p_val.add_argument("--config", default=None)
    p_val.set_defaults(func=_cmd_validate)
    sub.add_parser("presets", help="List all resolved EngineConfig presets.").set_defaults(func=_cmd_presets)
    _add_ayadi_subparser(sub)
    p_cmp = sub.add_parser("compare", help="Compare two or more presets on the same property_input.")
    p_cmp.add_argument("--input", required=True)
    p_cmp.add_argument("--presets", nargs="+", required=True)
    p_cmp.add_argument("--output", default=None)
    p_cmp.set_defaults(func=_cmd_compare)
    p_wi = sub.add_parser("what-if", help="Run non-mutating What-If mutations and compute delta report.")
    p_wi.add_argument("--input", required=True)
    p_wi.add_argument("--mutations", required=True)
    p_wi.add_argument("--preset", default=None)
    p_wi.add_argument("--config", default=None)
    p_wi.add_argument("--output", default=None)
    p_wi.set_defaults(func=_cmd_what_if)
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
