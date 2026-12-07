# Create the test file if it does not exist
if (-not (Test-Path test.txt)) {
    python generate_test_file.py
}

# Verify the test file (hello world) against its known SHA-256 hash
$expectedHash = "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
$actualHash = python file_hasher.py -file test.txt -alg sha256 -output print

# Reset the test file and try again if its hash does not match
if ($actualHash -cne $expectedHash) {
    Write-Host "Test file hash mismatch. Resetting test.txt..."
    python generate_test_file.py
    $actualHash = python file_hasher.py -file test.txt -alg sha256 -output print
}

if ($actualHash -cne $expectedHash) {
    Write-Host "FAIL: Test file hash does not match."
    exit 1
}

Write-Host "PASS: Test file hash matches."

Write-Host "`n=== Help menu ==="
python file_hasher.py -h

Write-Host "`n=== Print hash ==="
python file_hasher.py -file test.txt -output print

Write-Host "`n=== Save hash ==="
python file_hasher.py -file test.txt -output save

Write-Host "`n=== Print and save hash ==="
python file_hasher.py -file test.txt -output both

Write-Host "`n=== Compare matching hash ==="
python file_hasher.py -file test.txt -mode compare

Write-Host "`n=== SHA-512 ==="
python file_hasher.py -file test.txt -alg sha512 -output both

Write-Host "`n=== SHAKE-128 ==="
python file_hasher.py -file test.txt -alg shake_128 -output print

Write-Host "`n=== Missing file ==="
python file_hasher.py -file missing.txt

Write-Host "`n=== Unsupported algorithm ==="
python file_hasher.py -file test.txt -alg fakehash
