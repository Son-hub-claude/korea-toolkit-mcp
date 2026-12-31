# packages: jinja2
# task: render an HTML report from templates
from datetime import datetime

from jinja2 import DictLoader, Environment, StrictUndefined, select_autoescape

templates = {
    "base.html": "<html><body><h1>{% block title %}{% endblock %}</h1>{% block body %}{% endblock %}</body></html>",
    "macros.html": "{% macro badge(text) %}<span class='b'>{{ text }}</span>{% endmacro %}",
    "report.html": """{% extends "base.html" %}
{% from "macros.html" import badge %}
{% block title %}{{ title }}{% endblock %}
{% block body %}
<p>Generated {{ now|datefmt }}</p>
<table>
{% for item in items|sort(attribute="price", reverse=true) %}
  <tr class="{{ loop.cycle('odd', 'even') }}"><td>{{ loop.index }}</td><td>{{ item.name }}</td>
  <td>{{ "%.2f"|format(item.price) }}</td><td>{% if item.price > 10 %}{{ badge("premium") }}{% endif %}</td></tr>
{% endfor %}
</table>
<p>Total: {{ items|sum(attribute="price")|round(2) }}</p>
{% endblock %}""",
}

env = Environment(loader=DictLoader(templates), autoescape=select_autoescape(["html"]),
                  undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
env.filters["datefmt"] = lambda d: d.strftime("%Y-%m-%d %H:%M")

html = env.get_template("report.html").render(
    title="Inventory <2024>",
    now=datetime.now(),
    items=[{"name": "Lamp", "price": 25.0}, {"name": "Pen", "price": 1.5}],
)
with open("report.html", "w") as fh:
    fh.write(html)
print(html)
