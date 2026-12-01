import os

# One-line standup excuse, 118 chars: inside the 1-180 gate, one breath, payoff at the end.
ENTRY = "My alarm went off, my phone answered it, and the two of them agreed I needed more sleep, so standup lost the vote 2–1."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
