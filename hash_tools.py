"""Helper module for file hashing and saving or comparing hashes."""

import hashlib
import os

HASHES_FILE = "hashes.txt"


def create_hash(file_path, algorithm):
    """Return the hex hash string for file_path using algorithm."""
    # TODO: check algorithm in hashlib.algorithms_available
    # TODO: open file_path with open(file_path, "rb") and read bytes
    # TODO: hash bytes with hashlib.new(algorithm) and return .hexdigest()
    pass


def save_hash(file_path, algorithm, hash_value, hashes_file=HASHES_FILE):
    """Append file_path, algorithm, and hash_value to hashes_file."""
    # TODO: open hashes_file in "a" mode and write f"{file_path},{algorithm},{hash_value}\n"
    # TODO: close the file (or use with open(...))
    pass


def compare_hash(file_path, algorithm, hashes_file=HASHES_FILE):
    """Compare a fresh hash of file_path against the saved value in hashes_file."""
    # TODO: call create_hash(file_path, algorithm)
    # TODO: check os.path.exists(hashes_file) and read saved lines from hashes_file
    # TODO: split each line on "," and compare the saved hash with the new hash
    pass
