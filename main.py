import os

# Call: break of the repeatedly tapped $58.60 low, stop sweep into $57.40 demand.
ENTRY = "$57.42 \u2014 SOL failed to reclaim $60 after -17% in 7d; repeated taps on $58.60 support invite a stop sweep, flushing longs into the $57.40 demand zone before any real bounce."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
