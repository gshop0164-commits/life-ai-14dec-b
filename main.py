import os

LINE = "I asked my assistant to remind me to drink water; now it congratulates me on surviving Tuesdays like a houseplant with Wi-Fi."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
