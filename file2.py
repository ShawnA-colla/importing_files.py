a = int(input("Enter 1st number to add: "))
b = int(input("Enter 2nd number to add: "))
c = int(input("Enter 3rd number to add: "))

d = int(input("Enter 1st number to subtract: "))
e = int(input("Enter 2nd number to subtract: "))
f = int(input("Enter 3rd number to subtract: "))

g = int(input("Enter 1st number to multiply: "))
h = int(input("Enter 2nd number to multiply: "))
i = int(input("Enter 3rd number to multiply: "))

j = int(input("Enter number for division (numerator): "))
k = int(input("Enter number for division (denominator): "))

l = int(input("Enter number for remainder (dividend): "))
m = int(input("Enter number for remainder (divisor): "))

import file1

file1.add(a, b, c)
file1.sub(d, e, f)
file1.mul(g, h, i)
file1.quo(j, k)
file1.rim(l, m)