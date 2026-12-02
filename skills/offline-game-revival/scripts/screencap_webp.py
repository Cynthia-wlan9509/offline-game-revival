#!/usr/bin/env python3
"""screencap_webp.py — capture the locked Android device (or convert a PNG) straight to compact WebP.
Copyright (c) 2026 Cynthia-wlan9509 · MIT License · part of offline-game-revival: https://github.com/Cynthia-wlan9509/offline-game-revival

Screenshots for evidence and for AI review: a 1280px WebP is ~10x smaller than the raw PNG,
and the device is read from 交接/设备锁.json so it never shoots the wrong emulator.

Requires Pillow with WebP support. Examples (run from the project root):
    python screencap_webp.py -s 127.0.0.1:16512 -o evidence/main_city.webp
    python screencap_webp.py -o evidence/main_city.webp  # reads 交接/设备锁.json
    python screencap_webp.py --from-file screenshot.png -o evidence/view.webp
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
from pathlib import Path


def positive_int(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("Use a positive integer")
    return number


def quality_value(value: str) -> int:
    number = int(value)
    if not 0 <= number <= 100:
        raise argparse.ArgumentTypeError("Quality must be between 0 and 100")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serial", "-s", help="ADB serial; defaults to 交接/设备锁.json")
    parser.add_argument("--out", "-o", type=Path, required=True, help="Output .webp path")
    parser.add_argument("--max-dim", type=positive_int, default=1280, help="Longest edge (default: 1280)")
    parser.add_argument("--quality", type=quality_value, default=80, help="WebP quality (default: 80)")
    parser.add_argument("--full", action="store_true", help="Keep original dimensions")
    parser.add_argument("--from-file", type=Path, help="Convert a local PNG without using ADB")
    args = parser.parse_args()
    if args.out.suffix.lower() != ".webp":
        parser.error("--out must end with .webp")

    try:
        from PIL import Image, features

        if not features.check("webp"):
            raise RuntimeError("Pillow needs WebP support")
        if args.from_file:
            png = args.from_file.read_bytes()
        else:
            lock_path = Path("交接") / "设备锁.json"
            lock = json.loads(lock_path.read_text(encoding="utf-8-sig"))
            if not isinstance(lock, dict):
                raise ValueError("设备锁必须是 JSON 对象")
            serial = lock.get("serial")
            adb = lock.get("adb") or "adb"
            if not isinstance(serial, str) or not serial.strip() or not isinstance(adb, str):
                raise ValueError("设备锁缺少有效 serial / adb")
            if args.serial is not None and args.serial != serial:
                raise ValueError("显式设备编号与设备锁不一致，已停止截图")
            result = subprocess.run(
                [adb, "-s", serial, "exec-out", "screencap", "-p"],
                capture_output=True, timeout=30, check=False,
            )
            if result.returncode:
                raise RuntimeError(f"ADB screencap failed ({result.returncode}): "
                                   + result.stderr.decode("utf-8", errors="replace").strip())
            png = result.stdout

        with Image.open(io.BytesIO(png)) as source:
            if source.format != "PNG":
                raise ValueError("Input must be a PNG image")
            original_size = source.size
            image = source.convert("RGBA" if "A" in source.getbands() or "transparency" in source.info else "RGB")
        with image:
            if not args.full:
                image.thumbnail((args.max_dim, args.max_dim), Image.Resampling.LANCZOS)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            image.save(args.out, format="WEBP", quality=args.quality, method=4)
            webp_bytes = args.out.stat().st_size
            print(json.dumps({
                "out": str(args.out),
                "original_width": original_size[0], "original_height": original_size[1],
                "width": image.width, "height": image.height,
                "png_bytes": len(png), "webp_bytes": webp_bytes,
                "compression_ratio": round(len(png) / webp_bytes, 2),
            }, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
