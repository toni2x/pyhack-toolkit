# pyhack-toolkit
Curated set of tools for your hacking needs
# Python Ethical Hacking Toolkit

A simple, menu-based Python toolkit that combines four cybersecurity tools
(one from each course category) into one application.

- **Author:** Antonio Calder (individual project)
- **Course:** CBRS-2010 Python for Ethical Hackers, Manitoba Institute of Trades and Technology (MITT)

> **Authorized use only.** This toolkit is for education and for testing machines
> you own or have permission to test (for example, your own Kali VM or a lab VM on
> an isolated network). Never scan institutional, public or other students' systems.

---

## Features

| # | Tool | Category | What it does | Uses |
|---|------|----------|--------------|------|
| 1 | Nmap Port Scanner | 1. Reconnaissance and Scanning | Finds open ports and services on a target IP address | Nmap (external program) through `subprocess` |
| 2 | Nikto Web Scanner | 2. Exploitation and Attack Simulation | Checks a web server for known weaknesses | Nikto (external program) through `subprocess` |
| 3 | Suspicious Code Checker | 3. Monitoring and Defense | Reads a Python file and flags risky code such as `eval(`, `exec(` and `os.system(` | Python's built-in `os` |
| 4 | File Hash Checker | 4. Cryptography and Obfuscation | Creates a SHA-256 hash of a file and can compare it with a known hash | Python's built-in `hashlib` |

Every tool:
- takes its target or file from the user (nothing is hardcoded),
- validates the input before doing anything,
- handles errors (bad input, missing files, missing programs, timeouts, Ctrl+C) without crashing,
- returns to the main menu when it is finished.

---

## Project structure

```
python-ethical-hacking-toolkit/
├── toolkit.py               # Main file: shows the menu and runs the tools
├── tools/
│   ├── __init__.py          # Makes "tools" a Python package
│   ├── helpers.py           # Shared IP address check (used by tools 1 and 2)
│   ├── nmap_scan.py         # Tool 1 - Nmap Port Scanner
│   ├── nikto_scan.py        # Tool 2 - Nikto Web Scanner
│   ├── code_checker.py      # Tool 3 - Suspicious Code Checker
│   └── hash_checker.py      # Tool 4 - File Hash Checker
├── samples/
│   ├── suspicious_sample.py # Harmless test file for tool 3 (it is never run)
│   └── hash_test.txt        # Test file for tool 4
├── screenshots/             # Test evidence (one screenshot per test case)
├── TESTING.md               # Documented test cases and results
├── README.md                # This file
├── requirements.txt         # Python packages (none needed - see the file)
└── .gitignore               # Files Git should not upload
```

## Architecture

```
python3 toolkit.py   (main menu: options 1-5)
│
├── 1 ─► tools/nmap_scan.py ─────┐
│                                ├─► tools/helpers.py checks the IP address,
├── 2 ─► tools/nikto_scan.py ────┘   then subprocess.run() starts Nmap or Nikto
│
├── 3 ─► tools/code_checker.py ──► reads a .py file line by line, flags risky code
│
├── 4 ─► tools/hash_checker.py ──► reads a file, makes its SHA-256 hash, compares it
│
└── 5 ─► Exit
```

`toolkit.py` imports each tool from the `tools` folder and calls that tool's
`run()` function when the user picks it from the menu. When the tool finishes,
its results stay on screen and the user goes back to the menu.

---

## Requirements

- Kali Linux
- Python 3 (already installed on Kali)
- Nmap and Nikto (normally already installed on Kali; the install step below makes sure)

No extra Python packages are needed. The toolkit only uses Python's built-in
libraries: `subprocess`, `ipaddress`, `os` and `hashlib`.
`requirements.txt` is included but is empty on purpose, so there is nothing to `pip install`.

## Installation

```bash
# 1. Get the project (use ONE of these)
git clone https://github.com/toni2x/pyhack-toolkit.git
#    or unzip the submitted ZIP file

# 2. Go into the project folder
cd pyhack-toolkit

# 3. Install the two external programs (safe to run even if already installed)
sudo apt update
sudo apt install -y nmap nikto
```

## How to run

From inside the project folder:

```bash
python3 pyhack-toolkit.py
```

No `sudo` is needed. Choose an option by typing its number and pressing Enter.

## Usage

| Option | What to type | Example |
|--------|--------------|---------|
| 1. Nmap Port Scanner | The IP address of a machine you are allowed to scan | `127.0.0.1` |
| 2. Nikto Web Scanner | The IP address of a web server you are allowed to scan | `127.0.0.1` |
| 3. Suspicious Code Checker | The path to a Python (`.py`) file | `samples/suspicious_sample.py` |
| 4. File Hash Checker | The path to any file, then (optional) a known SHA-256 hash to compare | `samples/hash_test.txt` |
| 5. Exit | - | - |

Tips:
- After each tool finishes, press **Enter** to return to the main menu.
- Press **Ctrl+C** to stop a long scan and go back to the menu.
- For tool 4, you can get a known hash to compare with this Linux command:
  `sha256sum samples/hash_test.txt`

## Lab test setup (testing services)

Tools 1 and 2 need a target that you are allowed to scan. The simplest safe target is
the Kali VM itself (`127.0.0.1`) with its Apache web server turned on:

```bash
sudo apt install -y apache2        # already installed on most Kali systems
sudo systemctl start apache2       # turn the web server on
# ... run your tests ...
sudo systemctl stop apache2        # turn it off again when finished
```

A lab VM on an isolated host-only network (for example, Metasploitable 2) also works.
Tools 3 and 4 use the files in the `samples/` folder.

## Testing

All test cases, expected results and actual results are documented in
[TESTING.md](TESTING.md). Screenshots of each test are saved in `screenshots/`.

## Limitations and possible improvements

- Tools 1 and 2 accept one IPv4 address at a time (no hostnames or IP ranges).
- Tool 2 scans the default web port (80) only.
- Tool 3 searches for text, so it can flag harmless lines (such as comments) and it
  can miss code that is hidden in clever ways.
- Results are shown on screen only. A future version could save them to a report file,
  let the user choose ports, and add more risky code patterns.
