import os

LINE = "Fifth snooze logged — I've told your 9 a.m. meeting you're 'running late' so often it now sends you a calendar invite"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
