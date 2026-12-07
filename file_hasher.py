"""CLI script for creating, saving, and comparing file hash values."""

import argparse
import hashlib
import hash_tools


def main():
    """Parse command-line arguments and execute the requested operation."""

    # Initialize the command-line argument parser
    parser = argparse.ArgumentParser(
        description="Create, save, and compare file hash values."
    )

    # Define the required target file path
    parser.add_argument(
        "-file",
        type=str,
        required=True,
        help="Path to the file",
    )

    # Retrieve and sort the available hashing algorithms
    available_algorithms = ", ".join(sorted(hashlib.algorithms_available))

    # Allow algorithm selection, defaulting to SHA-256
    parser.add_argument(
        "-alg",
        type=str,
        default="sha256",
        help=f"Hashing algorithm (default: sha256). Available: {available_algorithms}",
    )

    # Define how the generated hash should be output
    parser.add_argument(
        "-output",
        choices=["print", "save", "both"],
        default="both",
        help="Print hash, save to hashes.txt, or both",
    )

    # Select between hash generation and comparison
    parser.add_argument(
        "-mode",
        choices=["hash", "compare"],
        default="hash",
        help="Create a hash or compare with saved hash",
    )

    args = parser.parse_args()

    # Validate the algorithm before executing the requested operation
    if args.alg not in hashlib.algorithms_available:
        parser.error(f"Unsupported algorithm: {args.alg}")

    try:
        if args.mode == "hash":
            # Generate the hash once for all output options
            hash_value = hash_tools.create_hash(args.file, args.alg)

            # Use independent conditions to support the "both" option
            if args.output in ("print", "both"):
                print(hash_value)

            if args.output in ("save", "both"):
                hash_tools.save_hash(args.file, args.alg, hash_value)
                print(f"Saved hash to {hash_tools.HASHES_FILE}")

        elif args.mode == "compare":
            # Compare against the saved hash without modifying it
            matched, message = hash_tools.compare_hash(args.file, args.alg)
            print(message)

            # Return a nonzero exit code if verification fails
            if not matched:
                raise SystemExit(1)

    # Handle missing files separately for a more descriptive error
    except FileNotFoundError as err:
        print(f"File not found: {err.filename}")
        raise SystemExit(1)

    # Handle other file I/O errors and invalid values
    except (OSError, ValueError) as err:
        print(f"An error occurred: {err}")
        raise SystemExit(1)


# Execute main only when the script is run directly
if __name__ == "__main__":
    main()