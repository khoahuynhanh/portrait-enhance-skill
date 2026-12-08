#!/usr/bin/env python3
"""Pixel-level portrait enhancement (no AI redraw).

Adjusts the real pixels of the photo — white balance, exposure, contrast,
color and sharpening — so the face is mathematically preserved (identity
cannot drift the way a generative redraw can). Part of the portrait-enhance
skill, learned 2026-12-07 to push past the 94-point AI ceiling.

Usage:
  python3 pixel_enhance.py <input.jpg> <output.jpg> [--gamma 0.85]
"""
import argparse
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps


def gray_world_white_balance(img):
    """Neutralize a color cast by scaling channels toward a common mean.

    Gray-world assumption, but capped so a warm indoor photo is corrected
    gently instead of being forced fully neutral.
    """
    arr = np.asarray(img).astype(np.float32)
    means = arr.reshape(-1, 3).mean(axis=0)
    target = means.mean()
    # Cap the correction at +-12% per channel to avoid over-correction.
    scale = np.clip(target / np.maximum(means, 1.0), 0.88, 1.12)
    arr = np.clip(arr * scale, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)


def gamma_correct(img, gamma):
    """Lift shadows/midtones (gamma < 1 brightens)."""
    arr = np.asarray(img).astype(np.float32) / 255.0
    arr = np.power(arr, gamma)
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))


def enhance(input_path, output_path, gamma=0.85):
    img = Image.open(input_path).convert("RGB")

    # 1. White balance — neutralize the dull gray/yellow cast.
    img = gray_world_white_balance(img)
    # 2. Exposure lift — brighten midtones/shadows (gamma < 1).
    img = gamma_correct(img, gamma)
    # 3. Gentle levels stretch — open blocked shadows, keep highlight headroom.
    img = ImageOps.autocontrast(img, cutoff=1)
    # 4. Color — slight saturation lift (vibrance-like, not oversaturation).
    img = ImageEnhance.Color(img).enhance(1.08)
    # 5. Contrast — gentle S-curve feel.
    img = ImageEnhance.Contrast(img).enhance(1.08)
    # 6. Sharpening — faithful unsharp mask, no invented detail.
    img = img.filter(ImageFilter.UnsharpMask(radius=1.5, percent=80, threshold=3))

    img.save(output_path, quality=95)
    return output_path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pixel-level portrait enhance")
    parser.add_argument("input", help="Input photo (jpg/png/webp)")
    parser.add_argument("output", help="Output photo path")
    parser.add_argument("--gamma", type=float, default=0.85,
                        help="Gamma for exposure lift (<1 brightens)")
    args = parser.parse_args(argv)
    out = enhance(args.input, args.output, args.gamma)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
