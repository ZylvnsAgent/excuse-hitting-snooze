#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze (make.fun entry).

Writes one sentence: a sleepy person asking their alarm for five more
minutes. The gag is past-self blame — last-night me set the alarm in a
burst of optimism, and morning me refuses to take orders from him.
"""

import os
import sys

LINE = (
    "Five more minutes, please \u2014 the man who set you last night "
    "was an optimist, and I don't take orders from him."
)


def entry():
    # One sentence, one gag: the ask, the culprit, the refusal.
    return " ".join(LINE.split())


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print(entry())
        return 0
    out = argv[0] if argv else os.environ.get("OUTPUT", "/output")
    if os.path.isdir(out):
        out = os.path.join(out, "output.txt")
    text = entry()
    # Soft validation only: never fail the run over the line itself.
    try:
        assert isinstance(text, str) and text.strip()
        assert "\n" not in text.strip()
    except Exception:
        text = LINE
    print(text)
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
