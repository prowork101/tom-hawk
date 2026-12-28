import subprocess
import sys
expected = 'Reviewed documents: 2/3\n'
actual = subprocess.check_output([sys.argv[1]], text=True)
assert actual == expected, actual
print("Report output: PASS")
