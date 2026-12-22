"""The Cat Clearly Did Not Knock Over That Mug.

Writes the bundled square artwork to /output/entry.png (or
$MAKEFUN_OUTPUT_DIR/entry.png for local runs). The picture: a chubby orange
tabby sitting choirboy-still beside a tipped red mug, coffee spilled across
the table and a trail of coffee paw prints leading straight to its paws —
while it wears its most convincing innocent face and looks anywhere else.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # the gate: at most 1 MiB, at most 1024x1024


def asset_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def main() -> int:
    source = asset_path()
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"asset.png is {size} bytes, over the {MAX_BYTES} cap", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Copy byte for byte: no re-encode, so the judged picture is exactly the
    # artwork committed beside this file.
    shutil.copyfile(source, dest)
    assert os.path.getsize(dest) == size
    print(f"wrote {dest} ({size} bytes) — the cat was never anywhere near it")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
