def three(x):
    res = ''
    while (x // 3) != 0:
        res += str(x%3)
        x = x//3
    res += str(x)
    return (str(res))[::-1]
ans = ''
for i in range(1, 173):
    ans = ''
    ans = three(i)
    if i % 3 == 0:
        ans += three(i)[-2:]
    else:
        ans += three(5*(i % 3))
    q = int(ans, 3)
    if q <= 173:
        print(int(ans, 3))