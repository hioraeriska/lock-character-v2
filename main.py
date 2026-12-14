import os

ENTRY = """SINTA FORMULA: swap name, keep locks.
1 BIBLE sheet front/3-4/side/back, 6 expressions, 4 poses + anchors: round face gap tooth; black twin braids red ties; mustard top indigo sarong; #E3A008/#27348B/#FFF3D6; wooden abacus; 4.5 heads. Sheet=law.
2 LOCK verbatim: "Sinta, gap tooth, black twin braids red ties, mustard top, indigo sarong, wooden abacus, flat 2D storybook"+[action][place][camera][light]. Neg: "different face, loose hair, outfit change, extra fingers, realistic".
3 seed 777, ref 0.8, LoRA SINTA 0.75 (min 0.65); wardrobe/prop fixed, locked bg plates, first+last keyframe, match-cut on abacus beads.
4 SOUND clone warm mezzo 140wpm/30s, same preset; dialogue first, lip-sync 2 frames ahead, mouth 70%+; market ambience -28 LUFS, voice -16, 4-note gamelan motif, SFX when seen.
5 720p best-of-3; reject braid/tie/tooth/abacus errors; deflicker +-2%, 12->24fps, upscale 2x, 1080x1920 CRF16.
FIX drift ref0.9 shot-only; outfit re-paste lock; sync -2f.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
