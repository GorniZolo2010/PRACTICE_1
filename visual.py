import core as c
a = int(input("write first number: "))
b = int(input("write second number: "))
op = input("write operation (+, -, *, /): ")
if op == "+":
    print(c.calculation.add(a, b))
elif op == "-":
    print(c.calculation.subtract(a, b))
elif op == "*":
    print(c.calculation.multiply(a, b))
elif op == "/":
    print(c.calculation.divide(a, b))