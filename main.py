
import subprocess
import sys

programs = [
    "assignment1_temperature.py",
    "assignment2_grade.py",
    "assignment3_number_checker.py",
    "atm_simulator.py"
]

for program in programs:
    print("\n==============================")
    print("Running:", program)
    print("==============================")

    subprocess.run([sys.executable, program])
