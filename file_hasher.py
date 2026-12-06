"""CLI script for creating, saving, and comparing file hash values."""

import argparse
import hashlib
import hash_tools

parser = argparse.ArgumentParser(
    description="Create, save, and compare file hash values."
)

parser.add_argument(
    "-file",
    type=str,
    required=True,
    help="Path to the file",
)

parser.add_argument(
    "-alg",
    type=str,
    default="sha256",
    help="Hashing algorithm (default: sha256)",
)

parser.add_argument(
    "-output",
    choices=["print", "save", "both"],
    default="both",
    help="Print hash, save to hashes.txt, or both",
)

parser.add_argument(
    "-mode",
    choices=["hash", "compare"],
    default="hash",
    help="Create a hash or compare with saved hash",
)

args = parser.parse_args()

if args.alg not in hashlib.algorithms_available:
    print(f"Unsupported algorithm: {args.alg}")
    exit()

try:
    if args.mode == "hash":
        # TODO: call hash_tools.create_hash(args.file, args.alg)
        # TODO: print and/or call hash_tools.save_hash(...) based on args.output
        pass
    elif args.mode == "compare":
        # TODO: call hash_tools.compare_hash(args.file, args.alg) and print result
        pass
except FileNotFoundError:
    print(f"File not found: {args.file}")
except Exception as err:
    print(f"An error occurred: {err}")
