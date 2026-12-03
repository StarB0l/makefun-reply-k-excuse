import os

LINE = "I read all three paragraphs twice, felt every emotion, and replied 'k' because my thumbs unionized against overtime."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
