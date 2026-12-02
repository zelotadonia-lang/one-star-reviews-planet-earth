"""One-star review of Planet Earth.

Entry for the make.fun bounty
u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.

The entry is a single one-line review, 122 characters long (rev2, D10).
Running this script writes that exact line to /output/entry.txt as UTF-8
with no trailing newline.
"""

LINE = "One star: the landlord fitted one bulb for the whole planet, it burns out every night, and the replacement takes 12 hours."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
