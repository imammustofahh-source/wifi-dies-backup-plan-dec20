# Wi-Fi Dies, One Sentence: The Funny Backup Plan (max 240 chars)
import os

LINE = "Backup plan: light 3 candles, move the router to the porch like a sick king, and teach Dad to win at charades using only the TV remote and yesterday's pizza box."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
