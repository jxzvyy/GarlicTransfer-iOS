#!/usr/bin/env bash
set -euo pipefail
out="$1"
mkdir -p "$out"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
ref=ab556fbe055e9b1534b08b475fdc4279939406bd
git init -q "$tmp/upstream"
git -C "$tmp/upstream" fetch --depth=1 https://github.com/earthonion/GarlicTransfer.git "$ref"
test "$(git -C "$tmp/upstream" rev-parse FETCH_HEAD)" = "$ref"
git -C "$tmp/upstream" archive FETCH_HEAD poc/local_worker | tar -xf - -C "$tmp"
src="$tmp/poc/local_worker"
python3 - "$src/garlic-local-worker.elf" <<'PY'
import hashlib, pathlib, sys
data = pathlib.Path(sys.argv[1]).read_bytes()
assert len(data) == 230672 and data[:4] == b"\x7fELF"
assert hashlib.sha256(data).hexdigest() == "69d553d2c24a9152bfed9e7dcdb843c85ff63748043f7f60aaf5b41e08740f4d"
PY
cp "$src/garlic-local-worker.elf" "$out/"
cp "$src/LICENSE" "$out/garlic-local-worker-LICENSE.txt"
printf '%s\n' "Unmodified official upstream helper; GPL-3.0." "Corresponding source: https://github.com/earthonion/GarlicTransfer/tree/$ref/poc/local_worker" > "$out/garlic-local-worker-source.txt"
