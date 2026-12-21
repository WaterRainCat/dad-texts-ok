#!/usr/bin/env python3
"""Text From Dad: write one dad text reply to entry.txt.

The whole entry is a single line — the reply a dad fires back at his kid.
It is written atomically (temp file in the same directory, then rename)
with mode 0644, to $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
import tempfile

LINE = (
    "Call your mother. You didn't answer her text, so she thinks you're "
    "dead. I told her you're fine. Don't make me a liar. -Dad"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
