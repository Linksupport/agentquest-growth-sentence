import os
import sys

SENTENCE = (
    "Make each daily check-in advance a badge's visible tier (Bronze, Silver, Gold), "
    "auto-minting the upgraded badge at every 7-day streak milestone, so members "
    "check in daily to level the badge and mint each new tier they unlock."
)

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(len(SENTENCE))

if __name__ == "__main__":
    main()
