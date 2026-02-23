
def get_east_animal(year:int) ->str:
    calendar = ("Дракон","Змея","Лошадь",
            "Овца","Обезьяна","Петух",
            "Собака","Свинья","Крыса",
            "Бык","Тигр","Заяц")

    #2000 year -2000 = 0, берем нулевой элемент из кортежа
    #1998 year - 2000 =-2, можно взять с конца -2 элемент
    # 1980 -2000 = -20, но элементов 12, -8 элемент или +4
    # 1944 тоже год обезьяны, как и 1980 (-56)
    if 0 == (dif := (year -2000)) <=11:
        return str(calendar[dif])
    elif dif<0:
        x=dif         
        while not 0 < x <=11:
            x+=12
        else:
            return str(calendar[x])    
    else: # положительные цисла больше 11: года старше 2011
        x=dif 
        while not 0<= x <=11:
            x-=12
        else:
            return str(calendar[x])   
            
year = int(input())

print(get_east_animal(year))