# 1-mashq
a = {1,2,3}
b = {2,3,4}

print(a - b)
# 2-mashq
arr = [[1,2],[3,4],[5]]
flat = [j for i in arr for j in i]
print(flat)
# 3-mashq
s = input()
res = "".join(dict.fromkeys(s))
print(res)
# 4-mashq
s = input()
res = ""

for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        if s[j] in temp:
            break
        temp += s[j]
    if len(temp) > len(res):
        res = temp

print(res)
# 5-mashq
b = input()
print(int(b, 2))
