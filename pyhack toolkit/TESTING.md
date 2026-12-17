# Test Documentation

## Test environment

- **Machine:** Kali Linux virtual machine in VMware Workstation
- **How the toolkit was started:** `python3 toolkit.py` from inside the project folder
- **External programs:** Nmap and Nikto
- **Authorized target for tools 1 and 2:** the Kali VM itself (`127.0.0.1`) with Apache
  started using `sudo systemctl start apache2`
- **Test files for tools 3 and 4:** `samples/suspicious_sample.py` and `samples/hash_test.txt`

Each tool has at least two test cases: one with valid input (it should work) and one with
invalid input or an error condition (it should show a clear error message, not crash).
The main menu is tested too.

## Test cases

| Test ID | Tool / module | Input or test condition | Expected result | Actual result | Pass / Fail | Evidence |
|---------|---------------|-------------------------|-----------------|---------------|-------------|----------|
| TC-01 | Main menu (`toolkit.py`) | Type `9` at the menu (not a valid option) | Message "Invalid choice. Please type a number from 1 to 5." The menu comes back after pressing Enter. | Showed "Invalid choice. Please type a number from 1 to 5." The menu came back after pressing Enter. | Pass | screenshots/TC-01.png |
| TC-02 | Main menu (`toolkit.py`) | Type `5` at the menu | Message "Goodbye! The toolkit is now closed." and the program ends cleanly. | Showed "Goodbye! The toolkit is now closed." and returned to the terminal with no errors. | Pass | screenshots/TC-02.png |
| TC-03 | Tool 1: Nmap Port Scanner (`tools/nmap_scan.py`) | Valid IP `127.0.0.1` (Apache running) | Nmap runs and lists `80/tcp open http`, then "Nmap scan complete. See the results above." | _Fill in from your Kali run_ | _Fill in_ | screenshots/TC-03.png |
| TC-04 | Tool 1: Nmap Port Scanner (`tools/nmap_scan.py`) | Invalid IP `999.10.10.10` | Error "'999.10.10.10' is not a valid IP address. Scan cancelled." Nmap is NOT run. | Showed "Error: '999.10.10.10' is not a valid IP address. Scan cancelled." Nmap did not run. | Pass | screenshots/TC-04.png |
| TC-05 | Tool 2: Nikto Web Scanner (`tools/nikto_scan.py`) | Valid IP `127.0.0.1` (Apache running) | Nikto scans the web server and lists findings (lines starting with `+`), then "Nikto scan complete." | _Fill in from your Kali run_ | _Fill in_ | screenshots/TC-05.png |
| TC-06 | Tool 2: Nikto Web Scanner (`tools/nikto_scan.py`) | Command injection attempt `127.0.0.1; whoami` | Rejected with "'127.0.0.1; whoami' is not a valid IP address. Scan cancelled." Nothing is run. | Showed "Error: '127.0.0.1; whoami' is not a valid IP address. Scan cancelled." Nothing was run. | Pass | screenshots/TC-06.png |
| TC-07 | Tool 3: Suspicious Code Checker (`tools/code_checker.py`) | Valid file `samples/suspicious_sample.py` | Lists each risky line with its line number and reason, then "5 suspicious item(s) found." | Listed lines 7 and 9 (`base64`), 12 (`eval(`), 13 (`exec(`) and 14 (`os.system(`), then "5 suspicious item(s) found. Review this file before running it!" | Pass | screenshots/TC-07.png |
| TC-08 | Tool 3: Suspicious Code Checker (`tools/code_checker.py`) | File that does not exist: `samples/missing.py` | Error "the file 'samples/missing.py' was not found." | Showed "Error: the file 'samples/missing.py' was not found." | Pass | screenshots/TC-08.png |
| TC-09 | Tool 4: File Hash Checker (`tools/hash_checker.py`) | Valid file `samples/hash_test.txt`, then paste the hash from `sha256sum samples/hash_test.txt` | Prints a 64-character SHA-256 hash that is the same as the `sha256sum` hash, then "MATCH: the file has NOT been changed." | Printed `019b3a0e6fa8517a368cebdad29fafb24ea9159baf96211664e5ee2da5590f9e` (same as `sha256sum`), then "MATCH: the file has NOT been changed." | Pass | screenshots/TC-09.png |
| TC-10 | Tool 4: File Hash Checker (`tools/hash_checker.py`) | Valid file `samples/hash_test.txt`, then paste an invalid hash `12345` | Error "that is not a SHA-256 hash (it must be 64 characters long)." | Showed "Error: that is not a SHA-256 hash (it must be 64 characters long)." | Pass | screenshots/TC-10.png |
