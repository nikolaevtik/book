from jinja2 import Environment, FileSystemLoader
from jinja2.loaders import FunctionLoader

persons = [
    {"name": "Alexsey", "old": 18, "weight": 78.5},
    {"name": "Nikolay", "old": 25, "weight": 82.3},
    {"name": "Ivan", "old": 33, "weight": 94},
]

def loadTpl(path):
    if path == "index":
        return "Имя {{ u.name}}, возраст {{ u.old }}"
    else:
        return "Данные {{u}}"

# file_loader = FileSystemLoader("store/templates")
file_loader = FunctionLoader(loadTpl)
env = Environment(loader=file_loader)


# tm = env.get_template("main.html")
tm = env.get_template("index")
msg = tm.render(u=persons[0])

print(msg)


import re
pattern = r"\d+"  # Для Python это просто строка, не код
text = "abc123def"
result = re.search(pattern, text)  # re интерпретирует строку как regex
print(result)