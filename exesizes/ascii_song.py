

s = input().lower() + ' запретил букву'
alphabet = "абвгдежзийклмнопрстуфхцчэюя"

for i, c in enumerate(alphabet):
    if c in s:
        
        print(s + f" {alphabet[i]}")
        s = s.replace(alphabet[i], "", -1).strip()
