from jinja2 import Template


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# per = Person("Fedor", "25")
cars =[{'model':"audi", 'price':23000},
       {'model':"Scoda", 'price':13000},
       {'model':"Volvo", 'price':25000},
       {'model':"BMW", 'price':24000},
       ]

# tpl = "Total price {{ cs | sum(attribute='price')}}"
# tpl = "Total price {{ cs | random}}"
tpl = "Total price {{ cs | replace('o','O')}}"
# per ={'name':'Fedor', 'age': 25}
# tm = Template("Hello, {{ p.name.upper() }}. Your age is {{p.age}}?")
tm = Template(tpl)

msg = tm.render(cs = cars)
print(msg)
