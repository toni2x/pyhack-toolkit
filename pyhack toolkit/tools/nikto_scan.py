# ==============================================================
#  Tool 2: Nikto Web Vulnerability Scanner
#  Category 2: Exploitation and Attack Simulation
#
#  What it does:
#    Runs the Nikto program against a web server to find known
#    security weaknesses, such as outdated software, risky files
#    and missing security headers.
#
#  How it works:
#    1. Ask the user for the web server's IP address.
#    2. Check (validate) that the IP address is real.
#    3. Run Nikto using Python's subprocess module.
#    4. Nikto prints what it finds on the screen.
# ==============================================================

import subprocess                       # lets Python run other programs, like nikto
from tools.helpers import is_valid_ip   # our IP address checker (tools/helpers.py)


# run() starts this tool. toolkit.py calls it when the user picks option 2.
def run():
    print("\n--- Tool 2: Nikto Web Vulnerability Scanner ---")
    print("Only scan web servers you own or have permission to test.\n")

    # Step 1: ask the user which web server to scan.
    # .strip() removes any spaces typed by accident.
    target = input("Enter the web server's IP address (example: 127.0.0.1): ").strip()

    # Step 2: validate the input BEFORE running nikto.
    # Only a real IP address is allowed, so nobody can sneak extra
    # options or system commands into the scan.
    if not is_valid_ip(target):
        # The f before the quotes lets us put a variable inside {curly brackets}.
        print(f"\nError: '{target}' is not a valid IP address. Scan cancelled.")
        return  # stop this tool here and go back to the menu

    # Step 3: run nikto.
    # The list below is the same as typing this in the terminal:
    #     nikto -h 127.0.0.1 -ask no
    #   -h      = the host (web server) to scan
    #   -ask no = do not pause to ask about sending results to the Nikto website
    print(f"\nScanning the web server at {target} with Nikto. This can take a few minutes...\n")
    try:
        # timeout=600 stops nikto if it runs longer than 600 seconds (10 minutes).
        result = subprocess.run(["nikto", "-h", target, "-ask", "no"], timeout=600)

        # Step 4: tell the user how it went.
        # A return code of 0 means the program finished without errors.
        if result.returncode == 0:
            print("\nNikto scan complete. Each line starting with + is a finding.")
        else:
            print("\nNikto reported a problem. Read the message above for details.")

    except FileNotFoundError:
        # This error happens when nikto is not installed on the computer.
        print("Error: Nikto is not installed. Install it with: sudo apt install nikto")

    except subprocess.TimeoutExpired:
        # This error happens when the scan runs longer than the timeout.
        print("\nError: the scan took longer than 10 minutes and was stopped.")
