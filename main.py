import os

LINE = "Performance review of my human: waters me like an apology, parks me in the dark, tells guests I'm thriving; I'm dropping leaves just to be heard."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
