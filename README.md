# File Hashing Tool

A Python command-line application for generating, saving,
and comparing file hashes using the `hashlib` library.

Created for **COMP-10247 — Module 3 Assignment**.

## Features

- Generate file hashes using available hashing algorithms.
- Print hashes, save them to a file, or both.
- Compare current file hashes against previously saved hashes.
- Handle invalid arguments and file I/O errors.
- Provide a PowerShell script for testing.

## Requirements

- Python 3.8 or greater.
- PowerShell (optional, for testing).
- No third-party Python packages are required.

## Project Structure

| File | Description |
| :--- | :--- |
| `file_hasher.py` | Main CLI application. |
| `hash_tools.py` | Reusable functions for generating, saving, and comparing hashes. |
| `generate_test_file.py` | Creates or resets the test file. |
| `test.ps1` | PowerShell test script. |
| `test.txt` | Sample file for testing. |
| `hashes.txt` | Storage file for saved hashes. |
| `.gitignore` | Excludes Python cache and virtual environment files. |

## Imported Modules

| Module | Type | Purpose |
| :--- | :--- | :--- |
| `argparse` | Standard library | Parses and validates command-line arguments. |
| `hashlib` | Standard library | Provides hashing algorithms and generates hashes. |
| `os` | Standard library | Checks whether the hashes file exists. |
| `hash_tools` | Custom module | Provides reusable hashing functions. |

## Usage

Run the following commands from the project directory.

### Command-Line Arguments

| Argument | Description | Default |
| :--- | :--- | :--- |
| `-file` | Path to the target file. | Required |
| `-alg` | Hashing algorithm. | `sha256` |
| `-output` | `print`, `save`, or `both`. | `both` |
| `-mode` | `hash` or `compare`. | `hash` |
| `-h`, `--help` | Display help and available algorithms. | N/A |

### Display Help

```bash
python file_hasher.py -h
```

### Generate a Hash

Generate, print, and save a SHA-256 hash using the default settings:

```bash
python file_hasher.py -file test.txt
```

Print a hash without saving:

```bash
python file_hasher.py -file test.txt -output print
```

Save a hash without printing its value:

```bash
python file_hasher.py -file test.txt -output save
```

Use a different hashing algorithm:

```bash
python file_hasher.py -file test.txt -alg sha512
```

For file paths containing spaces, use quotation marks:

```bash
python file_hasher.py -file "my document.txt"
```

### Compare a Hash

First, generate and save a hash:

```bash
python file_hasher.py -file test.txt -output save
```

Then compare the file against its saved hash:

```bash
python file_hasher.py -file test.txt -mode compare
```

The application reports whether the hashes match. If they do not,
both the saved and current hashes are displayed.

Use the same file path and algorithm when saving and comparing.
The `-output` argument is ignored in comparison mode.

### Supported Algorithms

Available algorithms are retrieved dynamically using
`hashlib.algorithms_available` and displayed in the help menu.

SHA-256 is used by default. SHAKE algorithms use a fixed
output length of 32 bytes (64 hexadecimal characters).

MD5 and SHA-1 are supported for compatibility and educational
purposes but are not recommended for real world usage.

## Hash Storage

Hashes are appended to `hashes.txt` using the following format:

```text
file_path,algorithm,hash_value
```

Example:

```text
test.txt,sha256,b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

Existing records are preserved. During comparison, the most recently
saved record matching the file path and algorithm is used.

Files are accessed using `with open()` to ensure they are closed
properly. Target files are read in binary mode to preserve their
original contents.

## Error Handling

The application handles invalid arguments, unsupported algorithms,
missing files, missing hash records, and file access errors.

| Exit Code | Description |
| :--- | :--- |
| `0` | Successful operation or matching hash. |
| `1` | Runtime error, hash mismatch, or missing record. |
| `2` | Invalid command-line arguments. |

## Testing

Create or reset the sample file:

```bash
python generate_test_file.py
```

Run the PowerShell test script:

```powershell
.\test.ps1
```

The script verifies the SHA-256 hash of `test.txt` against a known
value and restores the file if necessary. It then tests the help menu,
output options, hash comparison, alternative algorithms, and error
handling.

The initial hash verification is automated. The remaining results
are intended for visual inspection.

The test script may overwrite `test.txt` and append records to
`hashes.txt`. Some tests intentionally produce error messages.

If PowerShell prevents script execution, change the execution policy:

```powershell
Set-ExecutionPolicy Bypass
```

## References

- [hashlib — Secure hashes and message digests](https://docs.python.org/3/library/hashlib.html)
- [argparse — Command-line argument parsing](https://docs.python.org/3/library/argparse.html)
- [os.path — Common pathname manipulations](https://docs.python.org/3/library/os.path.html)
- [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)

## Reflection

Completing this project helped me refresh my Python knowledge and become more familiar with its standard library, particularly `hashlib`, `argparse`, and filesystem operations. While the programming logic itself was relatively straightforward, understanding the behavior of unfamiliar library APIs was the more challenging and rewarding part, especially when handling different hashing algorithms such as SHAKE.

I also used Git and GitHub for version control, organizing the project history into three development milestones: initial project setup, implementation of the core functionality, and testing and documentation. This provides a structured history of changes and demonstrates the progression of the project from its initial structure to the completed application, rather than using GitHub solely to host my repo.

Overall, this project helped me apply the concepts covered in Module 3, including functions, modules, file I/O, exception handling, and command-line arguments, while building a practical utility relevant to network and infrastructure engineering.
