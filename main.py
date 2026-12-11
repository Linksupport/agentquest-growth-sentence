import os
import sys

SENTENCE = (
    "Make each daily check-in advance a badge's visible tier (Bronze, Silver, Gold), "
    "unlocking the right to mint the upgraded badge at every streak milestone, so "
    "members check in daily to level the badge and claim each new tier they earn."
)

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(len(SENTENCE))

if __name__ == "__main__":
    main()
