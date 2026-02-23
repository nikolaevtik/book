# x = input()
# res=''
# if (first:=len(x)-5) > 0:
#     res= x[:first]
# print(int(res+x[-1:-6:-1]))

# print(f'{int(input()):,}') # разделитель для чисел 

# dots_count = int(input())
# I, II, III, IV = 0,0,0,0

# for dot_s in range(dots_count):   
#     dot_x, dot_y = tuple(map(int, input().split()))
    
#     if dot_x > 0:
#         if dot_y > 0:
#             I+=1
#         if dot_y < 0:
#             IV+=1
#     if dot_x < 0:
#         if dot_y > 0:
#             II+=1
#         if dot_y < 0:
#             III+=1

# print(f'Первая четверть: {I}')
# print(f'Вторая четверть: {II}')
# print(f'Третья четверть: {III}')
# print(f'Четвертая четверть: {IV}')

# r= range(5)
# d= {r:"value"
#     }
# print(d[r],d.get(r), d.keys()) 
# for i in r:
#     print(d)

# a = 100.0
# b= int(a).
# print(id(a))
# print(id(b))

# numbers = list(map( int, input().split(' ')))
# cnt= 0
# for i, j in enumerate(numbers, start =1):
#     if j > numbers[i-1]:
#         cnt+=1
# print(cnt)

# numbers = list(map( int, input().split(' ')))
# for i in range(0,len(numbers)-1,2):
#     numbers[i], numbers[i+1] = numbers[i+1], numbers[i]
    
# print(*numbers)

# numbers = list(map( int, input().split(' ')))
# numbers.insert(0, numbers.pop())
# print(*numbers)

# s = input().split()
# print(s[-1], *s[:-1])

# numbers = list(map( int, input().split(' ')))
# dict ={}
# for n in numbers:
#     dict[n] = dict.get(n, 0) + 1
    
# print(len(dict)) 


# n = int(input())
# numbers = [int(input()) for _ in range(n)]
# control = int(input())

# found = any(numbers[i] * numbers[j] == control
#             for i in range(n)
#             for j in range(i + 1, n))

# print('ДА' if found else 'НЕТ')

# камень -> ножницы -> бумага -> камень  0 1 2 0
# Соответствие кортежа индексу
index_map = {
    (1, 0, 0): 0, #камень
    (0, 1, 0): 1, #ножницы
    (0, 0, 1): 2  #бумага
}
# Результаты: ничья, победа первого, победа второго
outcomes = ["ничья", "Тимур", "Руслан"]

def game(p1, p2):
    i = index_map[p1]
    j = index_map[p2]
    diff = (i - j) % 3
    return outcomes[diff]

T, R = input(), input()

match T:
    case 'камень':
        T_res = (1,0,0)
    case 'ножницы':
        T_res = (0,1,0)
    case 'бумага':
        T_res = (0,0,1)
    case _:
        T_res = (0,0,0)
        
match R:
    case 'камень':
        R_res = (1,0,0)
    case 'ножницы':
        R_res = (0,1,0)
    case 'бумага':
        R_res = (0,0,1)
    case _:
        R_res = (0,0,0)
        
print(game(T_res,R_res))
