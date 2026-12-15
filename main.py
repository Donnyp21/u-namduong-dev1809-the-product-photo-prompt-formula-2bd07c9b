"""The Product Photo Prompt Formula.

Blind pairwise (6 candidates, kit criteria in order: formula+example,
every photographic decision slotted, reusable by 1-2 swaps, shootable
example, paste-ready compactness):
 A plain white-background 85mm line -- no slots, loses on criterion 2.
 B named slots with defaults + negative list + candle example.
 C lifestyle-props-heavy scene -- pretty, but props fight reusability.
 D bracket slots + explicit swap instruction -- most reusable.
 E marketplace-compliance version (true colour, no invented text).
 F reflection/shadow variants -- style-specific, narrow.
Winner: B+D+E combined -- named slots with defaults for angle,
background, light, lens, style and frame; a negative list; one filled
example resolving every slot; a swap-only instruction.
Gate: 1-780 characters and under 120 words.
"""

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT], [ANGLE: 3/4, eye-level], on [BACKGROUND: seamless warm-white], [LIGHT: softbox camera-left, white bounce right, soft shadow + faint reflection beneath], [LENS: 85mm, f/8, sharp front-to-back], [STYLE: premium catalogue, true colour, one lifestyle prop], [FRAME: 4:5, centred, product fills 80%], no text, logo distortion, extra objects or warped edges.
EXAMPLE: Studio e-commerce photo of a matte amber soy candle, 3/4 eye-level, on seamless warm-white, softbox camera-left with white bounce right, soft shadow and faint reflection beneath, 85mm f/8 sharp front-to-back, premium catalogue, true colour, one eucalyptus sprig, centred 4:5 frame filled 80%, no text or warped edges.
Swap only PRODUCT + prop; keep every other word."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, "entry must fit the 780-character gate"
    assert len(ENTRY.split()) < 120, "entry must stay under 120 words"
    print(ENTRY)


if __name__ == "__main__":
    main()
