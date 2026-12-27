"""One Sentence: The Lie You Tell Yourself Every Morning.

One sentence, at most 240 characters, no second sentence.
Three small promises everyone makes, ending on the oddly
specific late-night research spiral that breaks all three.
"""
import os

# Gemini's tabs/lunch/eleven structure was recognisable but
# flat at the end; swapping comment-reading for houseplant
# grudges gives the lie a memorable, specific collapse.
# Revision after running it: 151 of 240 chars, still exactly
# one sentence; no second sentence sneaks in after "eleven".
TEXT = (
    "Today I'll open only the tabs I need, eat lunch away "
    "from my keyboard, and be asleep by eleven instead of "
    "researching whether houseplants hold grudges."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 240, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
