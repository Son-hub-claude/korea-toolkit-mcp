# packages: sqlglot
# task: parse, transpile and optimize SQL
import sqlglot
from sqlglot import exp
from sqlglot.errors import ParseError
from sqlglot.optimizer import optimize

query = """
SELECT u.name, COUNT(o.id) AS orders, DATE_TRUNC('month', o.created_at) AS month
FROM users u JOIN orders o ON u.id = o.user_id
WHERE o.total > 100 AND u.active = TRUE
GROUP BY 1, 3 ORDER BY orders DESC LIMIT 10
"""

for dialect in ["mysql", "bigquery", "snowflake", "tsql"]:
    print(f"-- {dialect}")
    print(sqlglot.transpile(query, read="postgres", write=dialect, pretty=True)[0])

tree = sqlglot.parse_one(query, dialect="postgres")
print("tables:", [t.name for t in tree.find_all(exp.Table)])
print("columns:", sorted({c.sql() for c in tree.find_all(exp.Column)}))

built = exp.select("a", "b").from_("t").where("a > 1").order_by("b").limit(5)
print(built.sql(dialect="spark"))

schema = {"users": {"id": "INT", "name": "TEXT", "active": "BOOLEAN"},
          "orders": {"id": "INT", "user_id": "INT", "total": "DOUBLE", "created_at": "TIMESTAMP"}}
print(optimize(tree, schema=schema, dialect="postgres").sql(pretty=True))


def rename(node):
    if isinstance(node, exp.Table) and node.name == "users":
        node.set("this", exp.to_identifier("customers"))
    return node


print(tree.transform(rename).sql())
try:
    sqlglot.parse_one("SELECT (1")
except ParseError as e:
    print("error:", e.errors[0]["description"])
