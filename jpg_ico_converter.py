#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JPG / PNG <-> ICO 双向批量转换工具
==================================
依赖：Pillow（安装：pip install pillow）

用法：
    python jpg_ico_converter.py <模式> <输入文件或文件夹> [输出文件或文件夹] [-q 质量]

模式：
    jpg2ico  JPG/JPEG -> ICO
    png2ico  PNG -> ICO
    ico2jpg  ICO -> JPG（透明区域填白底）
    ico2png  ICO -> PNG（保留透明）

示例：
    # 单个文件，输出到同目录（只改扩展名）
    python jpg_ico_converter.py jpg2ico photo.jpg

    # 单个文件，指定输出
    python jpg_ico_converter.py ico2png icon.ico icon.png

    # 批量转换整个文件夹（输出到另一个文件夹）
    python jpg_ico_converter.py jpg2ico ./images ./icons

说明：
    - 输入可以是单个文件，也可以是文件夹；文件夹会批量转换其中所有匹配的文件。
    - 转 ICO 时保持原图尺寸（ICO 格式最大支持 256x256，超出部分自动等比缩放）。
    - 转 JPG 时透明区域以白色填充（JPG 不支持透明）；转 PNG 则保留透明。
    - -q/--quality 控制 JPG 输出质量（1-100，默认 90）。
"""

import argparse
import sys
from pathlib import Path

# Windows 控制台统一按 UTF-8 输出，避免中文乱码
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

try:
    from PIL import Image
except ImportError:
    sys.exit("缺少 Pillow 库，请先安装：pip install pillow")

ICO_MAX = 256  # ICO 格式支持的最大边长

MODES = {
    # 模式: (匹配的源扩展名, 输出扩展名)
    "jpg2ico": ({".jpg", ".jpeg"}, ".ico"),
    "png2ico": ({".png"}, ".ico"),
    "ico2jpg": ({".ico"}, ".jpg"),
    "ico2png": ({".ico"}, ".png"),
}


def convert_to_ico(src: Path, dst: Path) -> None:
    """JPG/PNG -> ICO：保持原图尺寸，超出 256 时等比缩放。"""
    with Image.open(src) as im:
        im = im.convert("RGBA")  # ICO 支持透明通道
        width, height = im.size
        if max(width, height) > ICO_MAX:
            scale = ICO_MAX / max(width, height)
            width, height = (max(1, round(width * scale)), max(1, round(height * scale)))
            im = im.resize((width, height), Image.Resampling.LANCZOS)
        # 显式只写入源图尺寸这一帧，避免 Pillow 默认写入整套标准尺寸
        im.save(dst, format="ICO", sizes=[(width, height)])


def convert_ico_to_jpg(src: Path, dst: Path, quality: int) -> None:
    """ICO -> JPG：取 ICO 内最大的图像，透明区域铺白底。"""
    with Image.open(src) as im:
        im = im.convert("RGBA")
        background = Image.new("RGB", im.size, (255, 255, 255))
        background.paste(im, mask=im.split()[3])
        background.save(dst, format="JPEG", quality=quality)


def convert_ico_to_png(src: Path, dst: Path) -> None:
    """ICO -> PNG：取 ICO 内最大的图像，保留透明通道。"""
    with Image.open(src) as im:
        im.save(dst, format="PNG")


def collect_files(input_path: Path, exts: set, mode: str) -> list:
    """把输入（文件或文件夹）展开为待转换的文件列表。"""
    if input_path.is_file():
        if input_path.suffix.lower() not in exts:
            sys.exit(f"不支持的文件类型：{input_path.name}（{mode} 需要 {sorted(exts)}）")
        return [input_path]
    if input_path.is_dir():
        files = sorted(
            p for p in input_path.iterdir()
            if p.is_file() and p.suffix.lower() in exts
        )
        if not files:
            sys.exit(f"文件夹中未找到匹配的文件：{input_path}（需要 {sorted(exts)}）")
        return files
    sys.exit(f"路径不存在：{input_path}")


def resolve_outputs(src_files: list, out_arg, new_ext: str) -> dict:
    """确定每个源文件对应的输出路径。"""
    if out_arg is None:
        return {src: src.with_suffix(new_ext) for src in src_files}

    out = Path(out_arg)
    if out.is_dir() or len(src_files) > 1 or not out.suffix:
        # 视为输出文件夹（不存在则自动创建；无扩展名的路径也按文件夹处理）
        out.mkdir(parents=True, exist_ok=True)
        return {src: out / (src.stem + new_ext) for src in src_files}
    # 单个文件时，视为输出文件路径
    return {src_files[0]: out}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="JPG/PNG 与 ICO 双向转换工具（支持单个文件 / 整个文件夹批量）",
        epilog="示例：python jpg_ico_converter.py jpg2ico ./images ./icons",
    )
    parser.add_argument("mode", choices=["jpg2ico", "png2ico", "ico2jpg", "ico2png"],
                        help="转换方向")
    parser.add_argument("input", help="输入文件或文件夹")
    parser.add_argument("output", nargs="?", default=None, help="输出文件或文件夹（默认与输入同目录）")
    parser.add_argument("-q", "--quality", type=int, default=90,
                        help="JPG 输出质量 1-100（默认 90）")
    args = parser.parse_args()

    if not 1 <= args.quality <= 100:
        sys.exit("质量参数必须在 1-100 之间")

    src_exts, new_ext = MODES[args.mode]
    src_files = collect_files(Path(args.input), src_exts, args.mode)
    outputs = resolve_outputs(src_files, args.output, new_ext)

    total = len(src_files)
    ok = 0
    for index, src in enumerate(src_files, 1):
        dst = outputs[src]
        try:
            if args.mode == "ico2jpg":
                convert_ico_to_jpg(src, dst, args.quality)
            elif args.mode == "ico2png":
                convert_ico_to_png(src, dst)
            else:
                convert_to_ico(src, dst)
        except Exception as exc:  # 单个文件失败不影响批量继续
            print(f"[{index}/{total}] 失败：{src.name} -> {exc}")
            continue
        ok += 1
        print(f"[{index}/{total}] 完成：{src} -> {dst}")

    print(f"\n共 {total} 个文件，成功 {ok} 个，失败 {total - ok} 个。")
    sys.exit(0 if ok == total else 1)


if __name__ == "__main__":
    main()
