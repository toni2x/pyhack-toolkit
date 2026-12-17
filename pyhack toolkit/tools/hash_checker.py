# ==============================================================
#  Tool 4: File Hash Checker (SHA-256)
#  Category 4: Cryptography and Obfuscation
#
#  What it does:
#    Creates a SHA-256 hash of a file. A hash is like a
#    fingerprint for a file: if even one letter in the file
#    changes, the hash changes completely. Comparing hashes shows
#    whether a file was changed or tampered with.
#
#  How it works:
#    1. Ask the user for the path to a file.
#    2. Check that the file exists.
#    3. Read the file and calculate its SHA-256 hash.
#    4. Optionally compare it with a hash the user already has.
# ==============================================================

import hashlib   # built-in library for creating hashes
import os        # built-in library for working with files and folders


# run() starts this tool. toolkit.py calls it when the user picks option 4.
def run():
    print("\n--- Tool 4: File Hash Checker (SHA-256) ---")

    # Step 1: ask the user which file to hash.
    # .strip() removes any spaces typed by accident.
    file_path = input("Enter the path to a file (example: samples/hash_test.txt): ").strip()

    # Step 2: validate - the file must exist.
    if not os.path.isfile(file_path):
        # The f before the quotes lets us put a variable inside {curly brackets}.
        print(f"\nError: the file '{file_path}' was not found.")
        return  # stop this tool here and go back to the menu

    # Step 3: read the file and calculate its hash.
    try:
        # "rb" means "read binary": read the file as raw bytes,
        # which is what the hash function needs.
        with open(file_path, "rb") as file:
            file_bytes = file.read()
    except OSError as error:
        # OSError means the file could not be opened or read
        # (for example: "Permission denied").
        print(f"\nError: could not read the file: {error}")
        return

    # sha256() creates the hash. hexdigest() turns it into
    # readable text: 64 letters and numbers.
    file_hash = hashlib.sha256(file_bytes).hexdigest()
    print(f"\nSHA-256 hash of {file_path}:")
    print(file_hash)

    # Step 4 (optional): compare with a hash the user already has.
    # .strip() removes extra spaces, and .lower() makes the text lowercase,
    # so "ABC" and "abc" count as the same.
    known_hash = input("\nPaste a known hash to compare (or press Enter to skip): ").strip().lower()

    if known_hash == "":
        print("Comparison skipped.")
    elif len(known_hash) != 64:
        # len() counts characters. A SHA-256 hash is always 64 characters long.
        print("Error: that is not a SHA-256 hash (it must be 64 characters long).")
    elif known_hash == file_hash:
        print("MATCH: the file has NOT been changed.")
    else:
        print("NO MATCH: the file is different. It may have been changed or tampered with!")
