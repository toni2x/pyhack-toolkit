# ==============================================================
#  Tool 1: Nmap Port Scanner
#  Category 1: Reconnaissance and Scanning
#
#  What it does:
#    Runs the Nmap program to find which ports (network "doors")
#    are open on a target computer, and which services use them.
#
#  How it works:
#    1. Ask the user for a target IP address.
#    2. Check (validate) that the IP address is real.
#    3. Run Nmap using Python's subprocess module.
#    4. Nmap prints its results on the screen.
# ==============================================================

import subprocess                       # lets Python run other programs, like nmap
from tools.helpers import is_valid_ip   # our IP address checker (tools/helpers.py)


# run() starts this tool. toolkit.py calls it when the user picks option 1.
def run():
    print("\n--- Tool 1: Nmap Port Scanner ---")
    print("Only scan machines you own or have permission to test.\n")

    # Step 1: ask the user which computer to scan.
    # .strip() removes any spaces typed by accident.
    target = input("Enter the target IP address (example: 127.0.0.1): ").strip()

    # Step 2: validate the input BEFORE running nmap.
    # Only a real IP address is allowed, so nobody can sneak extra
    # nmap options or system commands into the scan.
    if not is_valid_ip(target):
        # The f before the quotes lets us put a variable inside {curly brackets}.
        print(f"\nError: '{target}' is not a valid IP address. Scan cancelled.")
        return  # stop this tool here and go back to the menu

    # Step 3: run nmap.
    # The command is written as a list: ["program name", "argument"].
    # It is the same as typing "nmap 127.0.0.1" in the terminal.
    print(f"\nScanning {target} with Nmap. Please wait...\n")
    try:
        # timeout=300 stops nmap if it runs longer than 300 seconds (5 minutes).
        result = subprocess.run(["nmap", target], timeout=300)

        # Step 4: tell the user how it went.
        # A return code of 0 means the program finished without errors.
        if result.returncode == 0:
            print("\nNmap scan complete. See the results above.")
        else:
            print("\nNmap reported a problem. Read the message above for details.")

    except FileNotFoundError:
        # This error happens when nmap is not installed on the computer.
        print("Error: Nmap is not installed. Install it with: sudo apt install nmap")

    except subprocess.TimeoutExpired:
        # This error happens when the scan runs longer than the timeout.
        print("\nError: the scan took longer than 5 minutes and was stopped.")
