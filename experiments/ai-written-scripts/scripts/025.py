# packages: sqlalchemy
# task: blog models with the SQLAlchemy ORM
from typing import List

from sqlalchemy import ForeignKey, String, create_engine, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    posts: Mapped[List["Post"]] = relationship(back_populates="author", cascade="all, delete-orphan")


class Post(Base):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    author: Mapped[Author] = relationship(back_populates="posts")


engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add_all([
        Author(name="ann", posts=[Post(title="Hello"), Post(title="Again")]),
        Author(name="bob", posts=[Post(title="Yo")]),
    ])
    session.commit()

    stmt = select(Author).options(selectinload(Author.posts)).order_by(Author.name)
    for author in session.scalars(stmt):
        print(author.name, [p.title for p in author.posts])

    counts = select(Author.name, func.count(Post.id)).join(Post).group_by(Author.id)
    print(session.execute(counts).all())

    bob = session.scalars(select(Author).where(Author.name == "bob")).one()
    session.delete(bob)
    session.commit()
    print("posts left:", session.scalar(select(func.count()).select_from(Post)))
    print(session.get(Author, 1).name)
