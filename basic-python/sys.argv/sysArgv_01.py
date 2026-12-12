'''Identify each argument and its data type.
Remember the script name.python process.py sales.csv 500 3'''
import sys
a = sys.argv[1]
b = int(sys.argv[2])
c = int(sys.argv[3])
print(a)
print(b)
print(c)