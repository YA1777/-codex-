#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按路由结果调用 skill 并打印结构化输出"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.router import route  # noqa: E402
from core.policy import output_policy  # noqa: E402


def load_skill(dotted: str):
    # defense/ir_response -> skills.defense.ir_response
    domain, name = dotted.split("/", 1)
    mod = importlib.import_module(f"skills.{domain}.{name}")
    return mod


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("text", help="用户需求")
    ap.add_argument("--skill", help="强制某个 skill，如 defense/ir_response")
    args = ap.parse_args()

    r = route(args.text)
    policy = output_policy(r.scene)
    skills = [args.skill] if args.skill else r.skills
    print(json.dumps({"route": r.__dict__, "policy": policy}, ensure_ascii=False, indent=2))
    print("---")
    for s in skills:
        try:
            mod = load_skill(s)
            out = mod.run(args.text, platform=r.platform, scene=r.scene)
            print(f"## {s}")
            if isinstance(out, dict):
                print(json.dumps(out, ensure_ascii=False, indent=2))
            else:
                print(out)
        except Exception as e:
            print(f"## {s} ERROR: {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
