#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one compact, rerunnable formula (1-1000 chars) to /output/entry.txt.
Stdlib only, deterministic, offline, no input.
"""

import os
import sys

FORMULA = (
    "TEMPLATE: Pixar-style 3D, 9:16, 24fps, soft warm light. "
    "[CHAR] Milo: small orange tabby, big green eyes, blue knitted scarf. "
    "[SCENE] <action>. [MOTION] slow, smooth. "
    "WORKFLOW: 1) Sheet (front/side/back) + seed 4242 + reference image, "
    "reused verbatim. "
    "2) One prompt per scene, CHAR block pasted word-for-word. "
    "3) Kling 2.1 image-to-video, 5s, seed 4242, motion 0.3. "
    "4) Topaz upscale 1080x1920, 24fps, denoise 20. "
    "5) CapCut: 0.5s cross-dissolve. "
    "SOUND: Milo's meow = one ElevenLabs voice (stability 0.6, "
    "similarity 0.8) for every line; rain loop -18dB; one 60bpm piano track, "
    "-12dB, ducked under dialogue. "
    "QUALITY LOCK: same style token + seed + reference frame every prompt; "
    "reject clips where scarf/eyes change; regenerate seed-locked. "
    "SCENES: 1) Milo walks alone in gentle rain, lantern unlit. "
    "2) Lantern glows warm gold, rain turns to sparkles. "
    "3) Milo shares the light with friends under one big umbrella. "
    "CARRY-OVER: next scene starts from the last frame + same CHAR block + "
    "seed 4242."
)


def main() -> int:
    length = len(FORMULA)
    if not 1 <= length <= 1000:
        print(f"gate FAIL: entry is {length} chars, must be 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(f"wrote entry.txt: {length} chars (gate 1-1000: PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
