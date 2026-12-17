# ==============================================================
#  Tool 3: Suspicious Python Code Checker
#  Category 3: Monitoring and Defense
#
#  What it does:
#    Reads a Python (.py) file and warns about lines that contain
#    risky code that malware often uses, such as running hidden
#    code or running system commands.
#
#  Safety: the file is only READ. It is never run.
#
#  How it works:
#    1. Ask the user for the path to a .py file.
#    2. Check that the file exists and is a Python file.
#    3. Read the file one line at a time.
#    4. Print every line that contains risky code, then a summary.
# ==============================================================

import os   # built-in library for working with files and folders


# A dictionary of risky code to look for.
#   Left side  (the "key")   = the text to search for.
#   Right side (the "value") = why that code is risky.
# The name is in CAPITAL letters because this list never changes.
RISKY_CODE = {
    "eval(": "runs text as Python code (can hide malicious code)",
    "exec(": "runs text as Python code (can hide malicious code)",
    "os.system(": "runs a command on the operating system",
    "subprocess": "starts other programs",
    "socket": "opens network connections (could send data out)",
    "base64": "encodes text, which can be used to hide code",
}


# run() starts this tool. toolkit.py calls it when the user picks option 3.
def run():
    print("\n--- Tool 3: Suspicious Python Code Checker ---")

    # Step 1: ask the user which file to check.
    # .strip() removes any spaces typed by accident.
    file_path = input("Enter the path to a .py file (example: samples/suspicious_sample.py): ").strip()

    # Step 2a: validate - the file must exist.
    if not os.path.isfile(file_path):
        # The f before the quotes lets us put a variable inside {curly brackets}.
        print(f"\nError: the file '{file_path}' was not found.")
        return  # stop this tool here and go back to the menu

    # Step 2b: validate - the file must be a Python file.
    if not file_path.endswith(".py"):
        print("\nError: this tool only checks Python files (the name must end with .py).")
        return

    findings = 0  # counts how many risky lines we find

    # Step 3: read the file one line at a time.
    try:
        # open(..., "r") opens the file for reading.
        # errors="ignore" skips any strange characters instead of crashing.
        # "with" closes the file automatically when we are finished.
        with open(file_path, "r", errors="ignore") as file:

            # enumerate() gives us each line AND its line number (starting at 1).
            for line_number, line in enumerate(file, start=1):

                # Compare this line with every risky item in the dictionary.
                for risky_text, reason in RISKY_CODE.items():
                    if risky_text in line:
                        findings = findings + 1
                        print(f"\nLine {line_number}: found '{risky_text}' -> {reason}")
                        print(f"   Code: {line.strip()}")

    except OSError as error:
        # OSError means the file could not be opened or read
        # (for example: "Permission denied").
        print(f"\nError: could not read the file: {error}")
        return

    # Step 4: print a clear summary.
    print("\n----- Result -----")
    if findings == 0:
        print("No suspicious code found.")
    else:
        print(f"{findings} suspicious item(s) found. Review this file before running it!")
