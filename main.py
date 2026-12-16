"""Write one line: the text your cat would send you at 3 A.M.

Fixed text, byte-identical on every run.
"""

import os

# Revision pass 1: the specific 3:02 timestamp replaced a generic
# "last night" -- a real 3 A.M. text would know exactly when it happened.
INCIDENT = "i sat on your face at 3:02"
REASON = "because your breathing sounded lonely"
SIGN_OFF = "you're welcome"


def build_entry() -> str:
    return f"{INCIDENT} {REASON}. {SIGN_OFF}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    # Revision pass 2: enforce the gate -- exactly one line, at most
    # 120 characters, lowercase like a cat typing with its whole paw.
    assert "\n" not in entry
    assert len(entry) <= 120, len(entry)
    assert entry == entry.lower()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
