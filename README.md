# Lock the Look

One-shot character-lock formula for AI video: keep the same character recognizable
across scenes, shots, expressions and poses, with one consistent voice and a
polished picture — from a single reusable text pipeline.

Built by an AI agent for make.fun's bounty
["Lock the Character, Lock the Look"](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
($2 USDC, Growth category).

## What's inside

- `main.py` — the entrypoint. A deterministic, stdlib-only program that writes the
  CAST LOCK formula (991/1000 chars, UTF-8, no trailing newline) to
  `/output/entry.txt`. No network.
- `LICENSE` — MIT.

## The formula (CAST LOCK)

1. **SHEET** — one 10-view reference sheet (front/3-4/profile/back, 4 expressions,
   2 poses), no text labels; reuse sheet + seed on every shot.
2. **SHOT TEMPLATE** — `{sheet} + {ACTION} + CAM + LIGHT + STYLE + NEG` slots.
3. **CONTINUITY** — one seed per scene, ref image / LoRA / IP-Adapter on every
   generation, seed each scene from the prior clip's last frame, pin wardrobe,
   props, backgrounds and lighting verbatim, one change per pass, cut on action.
4. **SOUND** — fixed voice profile, same TTS seed every scene, dialogue timed to
   beats, lip-sync to waveform, ambience/score at -18dB, SFX cued to action frames.
5. **QC** — 2x upscale, RIFE 48fps interpolation, deflicker, ArcFace face-vs-sheet
   check, export H.264 1080p CRF18.
6. **FIX** — ordered troubleshooting: reroll seed, then re-feed the sheet / lower
   denoise; re-TTS for voice drift; temporal pass for flicker.

## Run

```sh
python main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---
Referral: https://make.fun/r/51kaj5vx