# packages: alembic sqlalchemy
# task: run database migrations with Alembic
from pathlib import Path
import shutil

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect

shutil.rmtree("migrations", ignore_errors=True)
Path("app.db").unlink(missing_ok=True)
url = "sqlite:///app.db"

cfg = Config("alembic.ini")
cfg.set_main_option("script_location", "migrations")
cfg.set_main_option("sqlalchemy.url", url)
command.init(cfg, "migrations")
cfg.set_main_option("sqlalchemy.url", url)

rev = command.revision(cfg, message="create users", rev_id="0001")
path = Path(rev.path)
text = path.read_text()
text = text.replace(
    'def upgrade() -> None:\n    """Upgrade schema."""\n    pass',
    'def upgrade() -> None:\n    op.create_table("users", sa.Column("id", sa.Integer, primary_key=True),\n'
    '                    sa.Column("name", sa.String(50), nullable=False))',
).replace(
    'def downgrade() -> None:\n    """Downgrade schema."""\n    pass',
    'def downgrade() -> None:\n    op.drop_table("users")',
)
path.write_text(text)

command.upgrade(cfg, "head")
engine = create_engine(url)
print(inspect(engine).get_table_names())
command.current(cfg, verbose=True)
command.history(cfg)
command.downgrade(cfg, "base")
print(inspect(engine).get_table_names())
