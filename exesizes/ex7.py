# s = input()
# cnt, new_max = 0,0

# for ch in s:
#     cnt = cnt + 1 if ch == "Р" else 0
#     new_max = max(new_max, cnt)

# print(new_max)
n = int(input())
word = "anton"
res =[]
for i in range(1, n + 1):
    s = input().lower()

    pos = 0
    for ch in s:
        if pos < len(word) and ch == word[pos]:
            pos += 1
    
    if pos == len(word):
        res.append(i)

print(*res)