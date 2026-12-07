# File Hashing Tool

A command-line Python application that generates, saves, and compares file hashes using Python's built-in `hashlib` library. Created for **COMP-10247 — Module 3 Assignment**.

## Features

- Generate a hash value for any file type.
- Select from hashing algorithms supported by the Python installation.
- Dynamically display available hashing algorithms in the help menu.
- Print the generated hash, save it to a file, or both.
- Compare a file's current hash against its most recently saved hash.
- Support variable-length SHAKE algorithms using a fixed output length.
- Handle invalid arguments and file I/O errors.
- Provide meaningful exit codes for scripting and automation.
- Include a PowerShell test script with automatic test file generation and restoration.

## Requirements

- Python 3.8 or greater.
- PowerShell (optional, for running the test script).
- No third-party Python packages are required.

## Project Structure

| File | Description |
| :--- | :--- |
| `file_hasher.py` | Main application entry point. Handles command-line arguments, application logic, and exception handling. |
| `hash_tools.py` | Custom module containing reusable functions for generating, saving, and comparing hashes. |
| `generate_test_file.py` | Utility script that creates or resets the test file with known contents. |
| `test.ps1` | PowerShell script for testing the application's command-line functionality. |
| `test.txt` | Test file containing `hello world`. |
| `hashes.txt` | Automatically generated storage file containing saved hash records. |
| `.gitignore` | Excludes generated data, Python cache files, and local development environment files from version control. |
| `README.md` | Project documentation. |

## Imported Modules

| Module | Type | Purpose |
| :--- | :--- | :--- |
| `argparse` | Standard library | Parses command-line arguments, validates input, and generates the help menu. |
| `hashlib` | Standard library | Provides hashing algorithms and generates file hashes. |
| `os` | Standard library | Provides filesystem utilities, including checking whether the hashes file exists. |
| `hash_tools` | Custom module | Provides reusable functions for generating, saving, and comparing hashes. |

## How to Use

Run the following commands from the project directory.

### Command-Line Arguments

| Argument | Description | Default |
| :--- | :--- | :--- |
| `-file` | Path to the target file. | Required |
| `-alg` | Hashing algorithm. | `sha256` |
| `-output` | Output method: `print`, `save`, or `both`. | `both` |
| `-mode` | Operation mode: `hash` or `compare`. | `hash` |
| `-h`, `--help` | Display the help menu and available hashing algorithms. | N/A |

### Display Help

```bash
python file_hasher.py -h
```

The help menu displays all available command-line arguments and an alphabetically sorted list of hashing algorithms supported by the current Python installation.

### Generate a Hash

Generate a SHA-256 hash using the default settings:

```bash
python file_hasher.py -file test.txt
```

Print the hash without saving:

```bash
python file_hasher.py -file test.txt -alg sha256 -output print
```

Save the hash without printing its value:

```bash
python file_hasher.py -file test.txt -alg sha256 -output save
```

Print and save the hash:

```bash
python file_hasher.py -file test.txt -alg sha256 -output both
```

For file paths containing spaces, enclose the path in quotation marks:

```bash
python file_hasher.py -file "my document.txt" -output print
```

### Supported Hashing Algorithms

The application dynamically supports hashing algorithms provided by Python's `hashlib` library through `hashlib.algorithms_available`.

The following algorithms are normally available across Python installations:

| Algorithm | CLI Identifier (`-alg`) | Digest Size (bits) | Hex Characters |
| :--- | :--- | ---: | ---: |
| MD5 | `md5` | 128 | 32 |
| SHA-1 | `sha1` | 160 | 40 |
| SHA-224 | `sha224` | 224 | 56 |
| SHA-256 (Default) | `sha256` | 256 | 64 |
| SHA-384 | `sha384` | 384 | 96 |
| SHA-512 | `sha512` | 512 | 128 |
| SHA3-224 | `sha3_224` | 224 | 56 |
| SHA3-256 | `sha3_256` | 256 | 64 |
| SHA3-384 | `sha3_384` | 384 | 96 |
| SHA3-512 | `sha3_512` | 512 | 128 |
| SHAKE-128 | `shake_128` | 256* | 64* |
| SHAKE-256 | `shake_256` | 256* | 64* |
| BLAKE2b | `blake2b` | 512 | 128 |
| BLAKE2s | `blake2s` | 256 | 64 |

\* SHAKE algorithms support variable-length digests. This application uses a fixed output length of 32 bytes (256 bits).

SHA-256 is the default algorithm. MD5 and SHA-1 are supported for compatibility and educational purposes but are not recommended due to known weaknesses.

Depending on the Python version and the platform it runs on, additional algorithms may be available. To display the complete list of algorithms available in the current Python environment, use the application's help menu:

```bash
python file_hasher.py -h
```

Alternatively, the available algorithms can be retrieved directly from Python's `hashlib` module:

```bash
python -c "import hashlib; print('\n'.join(sorted(hashlib.algorithms_available)))"
```

#### Usage Examples

```bash
python file_hasher.py -file test.txt -alg md5
python file_hasher.py -file test.txt -alg sha256
python file_hasher.py -file test.txt -alg sha512
python file_hasher.py -file test.txt -alg sha3_256
python file_hasher.py -file test.txt -alg shake_128
python file_hasher.py -file test.txt -alg shake_256
python file_hasher.py -file test.txt -alg blake2b
```


### Compare a Hash

First, generate and save a hash:

```bash
python file_hasher.py -file test.txt -alg sha256 -output save
```

Compare the current hash of the file against its previously saved hash:

```bash
python file_hasher.py -file test.txt -alg sha256 -mode compare
```

If the hashes match:

```text
MATCH: File has not changed.
```

If the hashes do not match, the application displays a mismatch message containing both the saved and current hash values:

```text
MISMATCH!
Saved: <previously saved hash>
Current: <current file hash>
```

The `-output` argument is ignored in comparison mode because comparison does not generate a new saved record.

## Hash Storage

Generated hashes are stored in `hashes.txt` using the following comma-delimited format:

```text
file_path,algorithm,hash_value
```

Example:

```text
test.txt,sha256,b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

The application uses append mode to preserve previously saved records.

When comparing a file, the application searches for records matching both the file path and the hashing algorithm. If multiple matching records exist, the most recently saved record is used.

Records are parsed from right to left to support file paths containing commas. Structurally incomplete records are skipped during comparison.

## Application Design

The application separates command-line interaction from reusable hashing functionality.

### `file_hasher.py`

Responsible for:

- Parsing and validating command-line arguments.
- Dynamically retrieving and displaying available hashing algorithms.
- Selecting the requested operation.
- Calling functions from `hash_tools`.
- Displaying results and error messages.
- Returning appropriate exit codes.

The application uses a `main()` function to prevent unintended execution when imported by another Python module.

The hash generation operation calculates the hash only once, regardless of whether the user chooses to print it, save it, or both.

### `hash_tools.py`

Contains three reusable functions:

| Function | Description |
| :--- | :--- |
| `create_hash()` | Reads a file in binary mode and returns its hexadecimal hash using the selected algorithm. |
| `save_hash()` | Appends a hash record to the hashes file. |
| `compare_hash()` | Retrieves the most recently saved matching hash and compares it against the current file hash. |

Files are opened using Python context managers (`with open()`) to ensure they are properly closed, including when exceptions occur.

Target files are read in binary mode to preserve their original contents without text decoding or newline conversion.

The `save_hash()` and `compare_hash()` functions also accept an optional storage file path, allowing them to operate on alternative hashes files without modifying the default storage file.

## Error Handling

The application handles common errors, including:

- Missing required command-line arguments.
- Invalid command-line argument values.
- Unsupported hashing algorithms.
- Missing target files.
- Missing hashes file.
- Missing saved hash records.
- File access and permission errors.
- Hash mismatches.


## Testing

### Generate or Reset the Test File

Run the following command to create or overwrite `test.txt`:

```bash
python generate_test_file.py
```

The generated file contains exactly:

```text
hello world
```

Its expected SHA-256 hash is:

```text
b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

Using known file contents and a predetermined hash value makes the initial hash generation test deterministic and repeatable.

### PowerShell Test

Run the following command from the project directory:

```powershell
.\test.ps1
```

The test script:

1. Generates `test.txt` if it does not exist.
2. Generates its SHA-256 hash and compares it against the known expected value.
3. Resets the test file's text "hello world" if its hash does not match.
4. Repeats the hash verification after resetting the file.
5. Stops if the generated hash still does not match.
6. Executes the remaining command-line test cases.

The script covers the following scenarios:

| Test | Expected Result |
| :--- | :--- |
| Missing test file | Automatically generates `test.txt`. |
| Modified test file | Automatically restores the original contents and verifies the hash again. |
| Known SHA-256 hash | Generated hash matches the predetermined value. |
| Help menu | Displays available command-line arguments and hashing algorithms. |
| Print only | Prints the generated hash. |
| Save only | Saves the hash to `hashes.txt`. |
| Print and save | Prints and saves the generated hash. |
| Matching hash | Reports a successful comparison. |
| SHA-512 | Generates a 128-character hexadecimal hash. |
| SHAKE-128 | Generates a 64-character hexadecimal hash. |
| Missing file | Displays a file-not-found error. |
| Unsupported algorithm | Displays an argument validation error. |

The initial SHA-256 verification is automated. The remaining tests are intended for visual inspection of the console output.

The missing-file and unsupported-algorithm tests intentionally produce error messages to verify error-handling behavior.

The test script appends records to the application's actual `hashes.txt` file. It also overwrites `test.txt` if its contents do not match the expected hash.

#### PowerShell Execution Policy

If PowerShell prevents script execution, change the Execution Policy:

```powershell
Set-ExecutionPolicy Bypass
```

Then execute the test script:

```powershell
.\test.ps1
```


## References

### Python Documentation

- [hashlib — Secure hashes and message digests](https://docs.python.org/3/library/hashlib.html)
- [argparse — Parser for command-line options and arguments](https://docs.python.org/3/library/argparse.html)
- [os.path — Common pathname manipulations](https://docs.python.org/3/library/os.path.html)
- [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)


## Reflection

Completing this project helped me refresh my Python knowledge and become more familiar with its standard library, particularly `hashlib`, `argparse`, and filesystem operations. While the programming logic itself was relatively straightforward, understanding the behavior of unfamiliar library APIs was the more challenging and rewarding part, especially when handling different hashing algorithms such as SHAKE.

I also used Git and GitHub for version control, organizing the project history into three development milestones: initial project setup, implementation of the core functionality, and testing and documentation. This provides a structured history of changes and demonstrates the progression of the project from its initial structure to the completed application, rather than using GitHub solely to host my repo.

Overall, this project helped me apply the concepts covered in Module 3, including functions, modules, file I/O, exception handling, and command-line arguments, while building a practical utility relevant to network and infrastructure engineering.