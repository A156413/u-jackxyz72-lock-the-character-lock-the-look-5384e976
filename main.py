"""Lock the Character, Lock the Look entry.

Writes one reusable AI-video formula (character reference sheet, identity
anchors, shot template, continuity, voice, finish) to /output/entry.txt.
Gate: 1-1000 UTF-8 characters.

Design note: the formula's core idea is verbatim reuse -- the identity
anchor block is written once and pasted unchanged into every shot prompt,
so consistency comes from never re-describing the character from memory.
The validation in main() therefore guards not just the length gate but
also that every pillar of that workflow (reference sheet, anchors, shot
template, seed, negative prompt, voice, finish) survives any future edit.
"""

import os

MAX_CHARS = 1000

ENTRY = """1) LOCK THE CHARACTER: First make a reference sheet: front/side/back turnaround + 6 expressions, one outfit. Write identity anchors once, paste verbatim into every prompt: [name, age, face shape, hair, outfit, palette hexes, proportions, signature prop]. Never re-describe from memory.
2) SHOT TEMPLATE: "[ANCHOR BLOCK], [action] in [setting], [shot size + camera move], [lighting], [style], seed [N], character reference attached." Negative: "different face, outfit change, extra fingers, morphing, text, watermark."
3) CONTINUITY: Same seed + reference images every shot; add a LoRA/character adapter if supported. Approve keyframes first, then animate between them; reject any shot where anchors drift.
4) VOICE & SOUND: One voice ID, fixed pitch/speed, all lines recorded in one session; room tone under dialogue, one music bed at -18 dB, effects below the voice.
5) FINISH: One color grade/LUT, one caption font, 1080p export, frame-by-frame check against the reference sheet."""


def main() -> None:
    # Fail loudly rather than submit an over-limit or incomplete formula.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    for pillar in ("reference sheet", "identity anchors", "SHOT TEMPLATE",
                   "seed", "LoRA", "Negative:", "VOICE", "FINISH"):
        assert pillar in ENTRY, f"missing pillar {pillar}"
    # All five numbered steps must be present and in order.
    positions = [ENTRY.index(f"{n})") for n in range(1, 6)]
    assert positions == sorted(positions), "numbered steps out of order"
    # No stray leading/trailing whitespace, and the UTF-8 byte length must
    # also fit the gate (guards against a future non-ASCII edit silently
    # inflating the encoded size past the character count).
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert len(ENTRY.encode("utf-8")) <= MAX_CHARS, "entry exceeds UTF-8 byte gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
