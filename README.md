# File Hashing Tool

Command-line Python script that generates a hash value for a file using `hashlib`, prints it or saves it to `hashes.txt`, and compares a file against its saved hash. Created for **COMP-10247 — Module 3 Assignment**.

## Requirements

- Python 3.8 or greater
- Uses Python standard library modules and the local `hash_tools` module (no third-party `pip install` needed).

## Files

- `file_hasher.py` — Main script that parses command-line arguments and runs hash or compare actions.
- `hash_tools.py` — Imported custom module with functions for hashing, saving, and comparing.
- `hashes.txt` — Text file storing comma-delimited hash records (`file_path,algorithm,hash_value`).

## Imported Modules

| Module | Type | Purpose |
| :--- | :--- | :--- |
| `argparse` | Standard library | Reads `-file`, `-alg`, `-output`, and `-mode` arguments and generates `-h` help. |
| `hashlib` | Standard library | Checks supported algorithms with `hashlib.algorithms_available` and computes hashes. |
| `os` | Standard library | Checks whether `hashes.txt` exists (`os.path.exists`). |
| `hash_tools` | Local module | Holds reusable `create_hash`, `save_hash`, and `compare_hash` functions. |

## How to Use

Show help:

```bash
python file_hasher.py -h
```

Create a hash and print it, save it, or both:

```bash
python file_hasher.py -file sample.txt -alg sha256 -output print
python file_hasher.py -file sample.txt -alg sha256 -output save
python file_hasher.py -file sample.txt -alg sha256 -output both
```

Compare a file against the saved hash in `hashes.txt`:

```bash
python file_hasher.py -file sample.txt -alg sha256 -mode compare
```

## SHAKE Algorithms

SHAKE-128 and SHAKE-256 use a fixed output length of 32 bytes (64 hexadecimal characters).

Reference: [Python documentation — SHAKE variable length digests](https://docs.python.org/3/library/hashlib.html#shake-variable-length-digests)

## Exit Codes

- `0`: Successful operation or matching hash.
- `1`: Failed comparison or operational error.
- `2`: Invalid command-line arguments.
