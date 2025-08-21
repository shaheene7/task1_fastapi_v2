from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import os
# Import your SQLAlchemy Base and DB URL
from db_config import Base, engine  
from models.tasks import Base as task_model_base

# Alembic Config object, provides access to .ini file values
config = context.config

# Optionally override sqlalchemy.url from db_config
config.set_main_option("sqlalchemy.url", os.getenv("URL_DATABASE"))

# Interpret the config file for Python logging.
fileConfig(config.config_file_name)

# Set target metadata for autogenerate
target_metadata = task_model_base.metadata

def run_migrations_offline():
    context.configure(
        url=os.getenv("URL_DATABASE"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
