# ==============================================================
#  Python Ethical Hacking Toolkit
#  Author: Antonio Calder
#  Course: CBRS-2010 Python for Ethical Hackers (MITT)
#
#  This is the MAIN file. It is the only file you run:
#      python3 toolkit.py
#
#  It shows a menu and runs the tool the user picks.
#  Each tool is written in its own file inside the "tools" folder.
#
#  FOR AUTHORIZED LAB USE ONLY. Only scan machines that you own
#  or have permission to test.
# ==============================================================

# Load (import) the four tool files from the "tools" folder,
# so that this file can use them.
from tools import nmap_scan      # Tool 1 - Reconnaissance and Scanning
from tools import nikto_scan     # Tool 2 - Exploitation and Attack Simulation
from tools import code_checker   # Tool 3 - Monitoring and Defense
from tools import hash_checker   # Tool 4 - Cryptography and Obfuscation


# This function prints the main menu on the screen.
def show_menu():
    print()
    print("=====================================================")
    print("           PYTHON ETHICAL HACKING TOOLKIT")
    print("          For authorized lab testing only")
    print("=====================================================")
    print("1. Nmap Port Scanner        (Reconnaissance)")
    print("2. Nikto Web Scanner        (Attack Simulation)")
    print("3. Suspicious Code Checker  (Monitoring and Defense)")
    print("4. File Hash Checker        (Cryptography)")
    print("5. Exit")


# This function runs the whole program.
# It shows the menu again and again until the user picks 5 (Exit).
def main():
    # "while True" repeats the code inside it forever,
    # until the program reaches the word "break".
    while True:
        # "try" works together with the two "except" parts below.
        # If the user presses Ctrl+C or Ctrl+D, the program jumps to
        # the matching "except" part instead of crashing.
        try:
            show_menu()

            # Ask the user to pick an option.
            # .strip() removes any spaces typed by accident.
            choice = input("\nChoose an option (1-5): ").strip()

            # Run the tool that matches the user's choice.
            # Each tool file has a function called run() that starts it.
            if choice == "1":
                nmap_scan.run()
            elif choice == "2":
                nikto_scan.run()
            elif choice == "3":
                code_checker.run()
            elif choice == "4":
                hash_checker.run()
            elif choice == "5":
                print("\nGoodbye! The toolkit is now closed.")
                break  # leave the loop, which ends the program
            else:
                # Anything that is not 1, 2, 3, 4 or 5 is invalid input.
                print("\nInvalid choice. Please type a number from 1 to 5.")

            # Pause so the user can read the results.
            # When they press Enter, the loop starts again and shows the menu.
            input("\nPress Enter to return to the main menu...")

        except KeyboardInterrupt:
            # Ctrl+C was pressed (for example, to stop a long scan).
            # Show a message, then the loop shows the menu again.
            print("\n\nStopped with Ctrl+C. Back to the main menu (choose 5 to exit).")

        except EOFError:
            # Ctrl+D was pressed, which means "no more input".
            # We cannot ask any more questions, so close the toolkit politely.
            print("\n\nNo more input (Ctrl+D). Goodbye!")
            break


# This line means: only start the toolkit when this file is run
# directly with "python3 toolkit.py". It is a standard Python habit.
if __name__ == "__main__":
    main()
