import os

ENTRY = "Sorry, my GPS took me home \u2014 to 2014. My parents grounded me, so I had to sneak out twice."


def validate(text):
    if not 1 <= len(text) <= 200 or not text.strip() or "\n" in text:
        raise ValueError("entry must be one non-empty line of at most 200 characters")
    return text


def main():
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
