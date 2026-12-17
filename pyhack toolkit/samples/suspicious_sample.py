# HARMLESS test file for Tool 3 (Suspicious Python Code Checker).
# It contains risky-looking code ON PURPOSE, so the checker has
# something to find. The toolkit only READS this file. It never runs it.
# Even if someone did run it, it would only print a few words.

import os
import base64

secret = base64.b64decode("aGVsbG8gd29ybGQ=")  # decodes to the text "hello world"
print(secret)

eval("print('this line used eval')")
exec("print('this line used exec')")
os.system("echo this is only a test")
