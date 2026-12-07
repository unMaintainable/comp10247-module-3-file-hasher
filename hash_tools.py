"""Helper module for file hashing and saving or comparing hashes."""

import hashlib
import os

# Default file for storing hash records
HASHES_FILE = "hashes.txt"


def create_hash(file_path, algorithm):
    """Return the hex hash string for file_path using algorithm."""

    # Validate the algorithm before reading the file
    if algorithm not in hashlib.algorithms_available:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    # Read in binary mode to preserve the original file contents
    with open(file_path, "rb") as file:
        data = file.read()

    # Create a hash object using the selected algorithm
    hasher = hashlib.new(algorithm, data)

    # SHAKE algorithms require an explicit digest length.
    # Use 32 bytes (64 hexadecimal characters) for consistency.
    # Reference: https://docs.python.org/3/library/hashlib.html#shake-variable-length-digests
    if hasher.name in ("shake_128", "shake_256"):
        return hasher.hexdigest(32)

    return hasher.hexdigest()


def save_hash(file_path, algorithm, hash_value, hashes_file=HASHES_FILE):
    """Append file_path, algorithm, and hash_value to hashes_file."""

    # Append a comma-delimited record without overwriting existing hashes
    with open(hashes_file, "a", encoding="utf-8") as file:
        file.write(f"{file_path},{algorithm},{hash_value}\n")


def compare_hash(file_path, algorithm, hashes_file=HASHES_FILE):
    """Compare a file's current hash against its saved hash."""

    # Ensure the hashes file exists before attempting comparison
    if not os.path.exists(hashes_file):
        return False, f"Hashes file not found: {hashes_file}"

    saved_hash = None

    # Search for a saved hash matching the file path and algorithm
    with open(hashes_file, "r", encoding="utf-8") as file:
        for line in file:
            # Split from the right to support file paths containing commas
            parts = line.rstrip("\n").rsplit(",", 2)

            # Skip malformed records
            if len(parts) != 3:
                continue

            saved_path, saved_algorithm, hash_value = parts

            # Keep the most recently saved matching hash
            if saved_path == file_path and saved_algorithm == algorithm:
                saved_hash = hash_value

    # Stop if no matching record was found
    if saved_hash is None:
        return False, f"No saved {algorithm} hash found for {file_path}"

    # Generate a fresh hash for comparison
    current_hash = create_hash(file_path, algorithm)

    if current_hash == saved_hash:
        return True, "MATCH: File has not changed."

    return False, f"MISMATCH!\nSaved: {saved_hash}\nCurrent: {current_hash}"
