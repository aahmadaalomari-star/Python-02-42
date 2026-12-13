#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

try:
    number = int(input())
except ValueError:
    print("Please enter a valid number.")
    sys.exit(1)

if number > 0:
    print("This number is positive.")
elif number < 0:
    print("This number is negative.")
else:
    print("This number is both positive and negative.")