# packages: sqlalchemy
# task: inventory database with SQLAlchemy Core
from sqlalchemy import (Column, Float, ForeignKey, Integer, MetaData, String, Table,
                        create_engine, delete, func, insert, select, text, update)

engine = create_engine("sqlite+pysqlite:///:memory:")
metadata = MetaData()

categories = Table("categories", metadata,
                   Column("id", Integer, primary_key=True),
                   Column("name", String, nullable=False))
products = Table("products", metadata,
                 Column("id", Integer, primary_key=True),
                 Column("name", String, nullable=False),
                 Column("price", Float),
                 Column("category_id", ForeignKey("categories.id")))
metadata.create_all(engine)

with engine.begin() as conn:
    conn.execute(insert(categories), [{"id": 1, "name": "tools"}, {"id": 2, "name": "toys"}])
    conn.execute(insert(products), [
        {"name": "hammer", "price": 12.5, "category_id": 1},
        {"name": "saw", "price": 20.0, "category_id": 1},
        {"name": "ball", "price": 5.0, "category_id": 2},
    ])
    conn.execute(update(products).where(products.c.name == "ball").values(price=6.0))
    conn.execute(delete(products).where(products.c.price > 15))

with engine.connect() as conn:
    stmt = (select(categories.c.name, func.count().label("n"), func.avg(products.c.price).label("avg"))
            .join_from(categories, products)
            .group_by(categories.c.name))
    for row in conn.execute(stmt):
        print(row.name, row.n, row.avg)
    rows = conn.execute(text("SELECT name FROM products WHERE price < :p"), {"p": 10}).mappings().all()
    print(rows)
    print(stmt.compile(engine))
