"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the complete AI animation video formula (Milo the Orange Cat and
the Rain Lantern) to /output/entry.txt. Entry: 933 characters.
"""
import os

ENTRY = (
    "FORMULA: Lock Once, Reuse Everywhere. TEMPLATE: 'Pixar-style 3D, 9:16, "
    "24fps, [CHARACTER], [ACTION], [SETTING], soft warm light, seed 42, ref "
    "Milo.png.' WORKFLOW: 1) character sheet; 2) lock seed 42 + ref image; "
    "3) stills in Midjourney; 4) motion in Runway Gen-4; 5) voices in "
    "ElevenLabs; 6) grade once in DaVinci Resolve. CHARACTER: Milo, orange "
    "tabby kitten, big green eyes, blue knitted scarf - identical words, "
    "seed 42, same ref every scene. VOICE: Milo = one warm mew (ElevenLabs "
    "'Milo-Warm'); soft rain ambience; gentle piano 70 BPM; music swells "
    "only in scene 3. QUALITY: 9:16, 24fps, Pixar 3D, soft warm light, "
    "smooth motion, zero flicker. SCENE 1: Milo walks alone in rain, "
    "lantern unlit, grey-blue light. SCENE 2: lantern glows warm gold, rain "
    "becomes sparkling light. SCENE 3: Milo and friends share one big "
    "umbrella, light shared. CONSISTENCY: seed 42, ref, palette, voice IDs "
    "carry forward; only action and light change."
)

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Verify the round-trip: what landed on disk must be exactly the formula.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == ENTRY, "entry.txt content mismatch"
assert written.strip(), "entry must not be blank"

print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
