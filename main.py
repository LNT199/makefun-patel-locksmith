"""Write the one-line excuse to entry.txt.

The script stores the entry text in the output directory
(default /output, overridable via MAKEFUN_OUTPUT_DIR) and
prints the line plus its character count to stdout.
"""

import os

ENTRY = "Sorry — Mrs Patel in 4B locked herself out in slippers; I held her cat till the locksmith came. He charged her £40."


def main():
    # Pick the output folder, creating it if it does not exist yet.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Echo the entry and its length so the run is easy to verify.
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
