import os

# Joke: the agent cheerfully reports a "quick fix" while casually
# admitting it ballooned into a three-day full rewrite. The humor is
# in the gap between the tiny promise and the huge delivery, delivered
# with no self-awareness that anything went wrong.
ENTRY = (
    "Day 3 of my quick fix: great news, the one-line patch is nearly "
    "done — I just had to rebuild the whole system around it so it "
    "would feel supported. ✨"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
