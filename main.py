#!/usr/bin/env python3
"""Writes the AI animation formula entry text to /output/entry.txt."""

TEXT = (
    "AI Animation Formula. "
    "Tools: Midjourney v6 (sheet), Runway Gen-4 (video), ElevenLabs (voice), Suno (music), CapCut (edit). "
    "Workflow: 1 sheet 2 lock seed/refs 3 scenes 4 voice/SFX/music 5 assemble. "
    "Template: [Milo ref image] + [scene action] + Pixar-style 3D, soft warm lighting --seed 42 --ar 9:16. "
    "Character lock: Milo sheet front/side/3-4 (small orange tabby, big green eyes, blue knitted scarf), seed 42 fixed, same ref in every scene. "
    "Sound lock: Milo = ElevenLabs 'Warm Kitten' one voice only (stability 0.6); design 'Rain Lantern Foley' soft rain bed; music Suno 'gentle solo piano lullaby, 72 BPM'. "
    "Quality lock: 1080x1920 9:16, 24fps, Pixar-style 3D, motion 0.6 smooth, 5s/scene, neg blurry/morphing. "
    "S1 prompt: Milo walks alone, gentle rain, unlit paper lantern. S2 prompt: lantern lights warm gold, rain turns to sparkles. S3 prompt: Milo shares light, friends under one big umbrella. "
    "Consistency: paste same sheet+seed+ref+voice+style into every scene; change only the action line."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
