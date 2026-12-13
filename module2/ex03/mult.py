#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

try:
    print("Enter the first number:")
    first = int(input())
    print("Enter the second number:")
    second = int(input())
except ValueError:
    print("Please enter valid numbers.")
    sys.exit(1)

result = first * second
print(f"{first} x {second} = {result}")

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")