#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

password = "Python is awesome"

attempt = input()

if attempt == password:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")