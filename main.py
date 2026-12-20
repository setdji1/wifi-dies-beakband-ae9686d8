import os

ENTRY = "When the Wi-Fi dies, I'll tie my messages to pigeons, open the window, and downgrade from broadband to beakband."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
