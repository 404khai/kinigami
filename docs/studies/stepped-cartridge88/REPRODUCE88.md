# Reproduce Take 88 (exploratory)

Baseline: `ab72f560a8d09d870c3138a841f101d62f2c5581`. Unzip into an empty directory, **not over an existing project**. The included repository-level Graft report is a historical snapshot, not an instruction to replace a newer report. The numbered entry is also provided on its own.

On Linux with Python 3.10.12, a C++17 compiler (tested GCC 11.4), Bash, taskset and the pinned Python wheels in `requirements84.txt`:

```sh
cd docs/studies/stepped-cartridge88
sha256sum -c SHA256SUMS
# Optional: set PYTHON=/path/to/venv/bin/python after installing the pins.
./replay88.sh
sha256sum -c SHA256SUMS
```

The replay does not need the network, Git, a Kin repository checkout, or upstream generated outputs other than the explicitly frozen inputs in the manifest. It regenerates 17 Take 88 and three Take 87 JSON outputs, then checks the expected finite-stock rejection and the surviving comparison bounds. `planbridge88.py` is an optional routing search, not evidence; `export88.py` is a mesh viewer export, not a separation check. The 20 generated outputs were also regenerated from a **sources-and-inputs-only** directory and compared as raw bytes to the delivered copies. See `manifest88.json` for the per-output hashes. `SHA256SUMS` covers every archived file except itself, including this note and the root report snapshot.

The scripts retain individual rows, not just pass flags. In particular, inspect `bridge88.json` for the internal interference, `drives88.json` and `selector_dry87.json` for drive assumptions, `servicepath88.json` for the ordered installed nut-removal path, and `frontier88.json`, `neighbor88.json` and `register88.json` together for the registered two-Kin sweep. No physical or acceptance result is produced.
