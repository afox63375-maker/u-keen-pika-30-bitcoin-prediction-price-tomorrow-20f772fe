"""Bitcoin Prediction Price Tomorrow — u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Writes one deterministic Bitcoin price prediction for the December 6, 2026
(UTC) close to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output).

Prediction text (winner C1, scored 10/10 against the five judging criteria):
a bounce call — the $42,000 low held twice after a -24.5% five-session crash,
forced selling is exhausted, and short-covering lifts price back above the
December 4 close of $45,500. Falsification: a break of $42,000 sends price
toward $40,000 instead.

Standard library only. Deterministic, no network access.
"""

import os
import sys

PREDICTION = (
    "Bitcoin closes December 6 at $46,850. "
    "The $42,000 low held twice after a -24.5% five-session crash, "
    "forced selling is exhausted and short-covering should lift price "
    "back above the $45,500 close. "
    "Wrong if $42,000 breaks \u2014 then $40,000 follows."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def main() -> int:
    text = PREDICTION
    encoded = text.encode("utf-8")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        print(
            f"error: prediction is {len(text)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: prediction is only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as f:
        f.write(encoded)
    # Post-write self-check: what landed on disk must be byte-identical to
    # the validated constant, with no trailing newline added by the writer.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != encoded or written.endswith(b"\n"):
        print("error: entry.txt on disk does not match the prediction",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
