import os

REPLY = (
    "Out of office: my human \u2014 the tall can-opener \u2014 is on vacation; "
    "for urgent matters, shake the treat bag, and if I don't come, it wasn't urgent."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REPLY)
    print(REPLY)


if __name__ == "__main__":
    main()
