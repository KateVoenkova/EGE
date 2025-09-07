s = '1' * 99
check = '111'
for i in range(len(s) // 3):
    s = s.replace('111', '22', 1)
    s = s.replace('222', '11', 1)

print(len(s))
