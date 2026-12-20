import os

# One-sentence backup plan: pigeons carry the messages when Wi-Fi fails.
ENTRY = "When the Wi-Fi dies, I'll tie my messages to pigeons, open the window, and downgrade from broadband to beakband."

def main():
    assert ENTRY.endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 280, "entry too long"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
