# ==============================================================
#  helpers.py - a small helper function shared by two tools
#
#  The Nmap tool and the Nikto tool both need to check that the
#  user typed a real IP address. Instead of writing that check
#  twice, we write it ONCE here and both tools use it.
#  This is what "reusable code" means.
# ==============================================================

import ipaddress   # built-in Python library that understands IP addresses


# This function answers one question: "Is this text a real IPv4 address?"
# It returns True  for text like "192.168.56.101"
# and returns False for text like "999.1.1.1", "hello" or "127.0.0.1; whoami".
def is_valid_ip(text):
    try:
        # Try to turn the text into an IPv4 address.
        # If the text is not a real IP address, Python raises
        # (throws) a ValueError, and we jump down to "except".
        ipaddress.IPv4Address(text)
        return True
    except ValueError:
        return False
