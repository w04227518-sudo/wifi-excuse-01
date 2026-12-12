import os

LINE = (
    "Sorry, I'm not down — I'm setting boundaries: 43 devices, your neighbor's "
    "microwave, and getting unplugged whenever you're mad is a lot for one blinking light."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
