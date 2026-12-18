#!/usr/bin/env python3
"""Dev mode: rebuild out/NAME.scad whenever NAME/*.py changes.

Usage: tools/dev.py NAME [--no-open]

Runs `make out/NAME.scad` once, launches `openscad out/NAME.scad` (which
auto-reloads when the file changes), then polls NAME/*.py and re-runs make
on every change. Ctrl-C stops the watcher and closes openscad.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

POLL_SECONDS = 0.5


def snapshot(src_dir: Path) -> dict:
    return {p: p.stat().st_mtime_ns for p in src_dir.glob("*.py")}


def build(target: str) -> bool:
    ok = subprocess.run(["make", target]).returncode == 0
    print(f"[dev] {'built' if ok else 'BUILD FAILED'}: {target}", flush=True)
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("name", help="object name (directory NAME/ containing NAME.py)")
    ap.add_argument("--no-open", action="store_true", help="don't launch openscad")
    args = ap.parse_args()

    src_dir = Path(args.name)
    if not (src_dir / f"{args.name}.py").is_file():
        sys.exit(f"no such object: {src_dir}/{args.name}.py")

    scad = f"out/{args.name}.scad"
    # Initial build (make skips it if the .scad is already up to date).
    build_ok = build(scad)

    viewer = None
    if not args.no_open and Path(scad).exists():
        viewer = subprocess.Popen(["openscad", scad])
        print(f"[dev] running: openscad {scad}", flush=True)
    elif not args.no_open:
        print(f"[dev] {scad} not built yet; run `openscad {scad}` once it is", flush=True)

    seen = snapshot(src_dir)
    print(f"[dev] watching {src_dir}/*.py (Ctrl-C to quit)", flush=True)
    try:
        while True:
            time.sleep(POLL_SECONDS)
            now = snapshot(src_dir)
            if now != seen:
                seen = now
                build(scad)
                if viewer is None and not args.no_open and Path(scad).exists():
                    viewer = subprocess.Popen(["openscad", scad])
    except KeyboardInterrupt:
        print()
    finally:
        if viewer and viewer.poll() is None:
            viewer.terminate()
    return 0


if __name__ == "__main__":
    sys.exit(main())
