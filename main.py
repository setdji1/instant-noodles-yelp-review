import os

ENTRY = (
    "★☆☆☆☆ I'm packet three this week, boiled at 2:13am in your coffee mug "
    "because the pot's been 'soaking' since Monday — you didn't need dinner, "
    "you needed a witness for the 9am deadline."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
