x = 81 ** 17 + 3 ** 24 - 45
s = ""
while x != 0:
    s += str(x % 9)
    x //= 9
s = s[::-1]
print(s.count("8"))