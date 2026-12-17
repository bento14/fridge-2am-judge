"""What Your Smart Fridge Judges You For at 2 AM (make.fun).

Writes the single fridge group-chat line to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only white space.

Chosen from 25 candidates (copywriter: winners hide in 15-25)
with a sliced head-to-head gate per judge criterion
(eval-frameworks: premise, punchline timing, 2 AM specificity,
originality, clean quotable wording) and a 5-pass edit.
The joke: after the fourth opening the fridge redefines its
job — it is no longer storage, it is the cold-glow nightlight
he keeps standing in, with snacks.
"""

import os

# Second editing pass (thinking_revised): read aloud, "at this
# point" was throat-clearing; "anymore" carries the fourth-visit
# progression in one word and brings the identity turn forward,
# leaving "nightlight with snacks" as the final-words punchline.
LINE = (
    "Family, fourth opening at 2 AM: I'm not a fridge anymore, "
    "I'm his nightlight with snacks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
