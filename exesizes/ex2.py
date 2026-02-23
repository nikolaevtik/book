from jinja2 import Template

persons = [
    {"name": "alexsey", "old": 18, "wieight": 78.9},
    {"name": "nikolai", "old": 28, "wieight": 76.9},
    {"name": "ivan", "old": 33, "wieight": 77.9},
    {"name": "maks", "old": 25, "wieight": 78.6},
]

html = """
{% macro list_users(list_of_users) -%}
<ul>
{% for u in list_of_users -%}
    <li>{{u.name | title }} {{caller(u)}}
{%- endfor %}
</ul>
{%- endmacro %}
{% call(user) list_users(users) %}
    <ul>
    <li>age: {{user.old}}
    <li> weight: {{user.wieight}}
    </ul>
{% endcall -%}

"""
# {{list_users(users)}}
tm = Template(html)
msg = tm.render(users=persons)
print(msg)
