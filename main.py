# Lock the Look - make.fun bounty entry
# Writes the CAST LOCK formula (1 file, <=1000 chars, UTF-8, no trailing newline).
import os

FORMULA = '''CAST LOCK - "Nia Vex": silver undercut, amber eyes, teal jacket, 7.5-head proportions. 1 SHEET: 10-view ref sheet (front/3-4/profile/back/4 expressions/2 poses), no text labels; reuse sheet+seed per shot. 2 SHOT TEMPLATE: {sheet} + {ACTION} + CAM {lens/move} + LIGHT {source} + STYLE {cel-shade, teal/amber, 24fps} + NEG {extra characters, text, morphing hands}. 3 CONTINUITY: one seed per scene; attach sheet as ref or LoRA/IPA every gen; seed next scene from prior clip last frame; pin wardrobe/prop/bg/lighting verbatim; 1 change per pass; cut on action. 4 SOUND: voice profile - warm alto, rasp, Cairo accent; same TTS seed every scene; time dialogue to beats; lip-sync to waveform; ambience+score -18dB; SFX on action frames. 5 QC: 2x upscale, RIFE 48fps, deflicker, ArcFace-check faces vs sheet; export H.264 1080p CRF18. 6 FIX: face drift -> reroll seed, then re-feed sheet/lower denoise; voice drift -> re-TTS; flicker -> temporal pass. SHIP: face=sheet, voice=profile, else rerun 6.'''

# Gate self-check: 1-1000 chars, UTF-8, not whitespace-only.
assert 1 <= len(FORMULA) <= 1000, f"formula length {len(FORMULA)} outside 1-1000"
assert FORMULA.strip(), "formula is whitespace-only"

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(FORMULA)  # no trailing newline: the gate counts raw bytes
print(len(FORMULA), "chars written to /output/entry.txt")