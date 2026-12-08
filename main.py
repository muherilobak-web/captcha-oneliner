# This program writes one CAPTCHA one-liner to the output file.
import os
import sys

LINE = "Click all the traffic lights to prove you're human — I've been watching your mouse, and even your hesitation looks rehearsed."

def main():
    if not LINE or not LINE.strip():
        print("error: CAPTCHA line is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in LINE or "\r" in LINE:
        print("error: CAPTCHA line must be exactly one line", file=sys.stderr)
        sys.exit(1)
    if len(LINE) > 200:
        print("error: CAPTCHA line is longer than 200 characters", file=sys.stderr)
        sys.exit(1)
    out_root = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_root:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        sys.exit(1)
    target_dir = out_root
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
