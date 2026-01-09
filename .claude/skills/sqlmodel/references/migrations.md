# Database Migrations with Alembic

## Table of Contents
- Alembic Setup
- Creating Migrations
- Running Migrations
- Common Migration Operations
- Rollback Operations
- Data Migrations

## Alembic Setup

### Install Alembic

```bash
uv add alembic
```

### Initialize Alembic

```bash
uv run alembic init alembic
```

This creates:
- `alembic/` directory with migration files
- `alembic.ini` configuration file

### Configure Alembic for SQLModel

Edit `alembic/env.py`:

```python
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from sqlmodel import SQLModel

# Import all your models here so Alembic can detect them
from app.models import User, Task, Tag  # Import your models

# this is the Alembic Config object
config = context.config

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Set target metadata to SQLModel's metadata
target_metadata = SQLModel.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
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
```

### Configure Database URL

Edit `alembic.ini`:

```ini
# For SQLite
sqlalchemy.url = sqlite:///database.db

# For PostgreSQL
# sqlalchemy.url = postgresql://user:pass@localhost/dbname
```

Or use environment variable in `alembic/env.py`:

```python
import os
from sqlalchemy import engine_from_config

config = context.config
# Override sqlalchemy.url from environment
db_url = os.getenv("DATABASE_URL", "sqlite:///database.db")
config.set_main_option("sqlalchemy.url", db_url)
```

## Creating Migrations

### Auto-generate Migration

```bash
# Create migration by detecting model changes
uv run alembic revision --autogenerate -m "Add task model"
```

This compares your SQLModel definitions against the current database schema and generates a migration.

### Create Empty Migration

```bash
# Create empty migration for manual edits
uv run alembic revision -m "Add custom constraint"
```

### Migration File Structure

Generated file: `alembic/versions/abc123_add_task_model.py`

```python
"""Add task model

Revision ID: abc123
Revises: xyz789
Create Date: 2024-01-09 10:30:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = 'abc123'
down_revision = 'xyz789'  # Previous migration
branch_labels = None
depends_on = None

def upgrade() -> None:
    """Apply changes to database."""
    # Migration code here
    pass

def downgrade() -> None:
    """Revert changes to database."""
    # Rollback code here
    pass
```

## Running Migrations

### Apply All Pending Migrations

```bash
uv run alembic upgrade head
```

### Apply Specific Migration

```bash
# Upgrade to specific revision
uv run alembic upgrade abc123

# Upgrade one version forward
uv run alembic upgrade +1
```

### Check Current Version

```bash
uv run alembic current
```

### View Migration History

```bash
uv run alembic history
```

## Common Migration Operations

### Create Table

```python
def upgrade() -> None:
    op.create_table(
        'task',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(length=200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('is_completed', sa.Boolean(), default=False),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('user.id')),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_task_title', 'task', ['title'])

def downgrade() -> None:
    op.drop_index('ix_task_title', table_name='task')
    op.drop_table('task')
```

### Add Column

```python
def upgrade() -> None:
    op.add_column('task', sa.Column('priority', sa.String(length=20)))

def downgrade() -> None:
    op.drop_column('task', 'priority')
```

### Modify Column

```python
def upgrade() -> None:
    # Change column type
    op.alter_column('task', 'title',
                    type_=sa.String(length=500),
                    existing_type=sa.String(length=200))

    # Make column nullable
    op.alter_column('task', 'description',
                    nullable=True,
                    existing_nullable=False)

def downgrade() -> None:
    op.alter_column('task', 'title',
                    type_=sa.String(length=200),
                    existing_type=sa.String(length=500))
    op.alter_column('task', 'description',
                    nullable=False,
                    existing_nullable=True)
```

### Drop Column

```python
def upgrade() -> None:
    op.drop_column('task', 'old_field')

def downgrade() -> None:
    op.add_column('task', sa.Column('old_field', sa.String()))
```

### Add Foreign Key

```python
def upgrade() -> None:
    op.create_foreign_key(
        'fk_task_user',
        'task', 'user',
        ['user_id'], ['id']
    )

def downgrade() -> None:
    op.drop_constraint('fk_task_user', 'task', type_='foreignkey')
```

### Add Index

```python
def upgrade() -> None:
    op.create_index('ix_task_user_status', 'task', ['user_id', 'is_completed'])

def downgrade() -> None:
    op.drop_index('ix_task_user_status', table_name='task')
```

### Add Unique Constraint

```python
def upgrade() -> None:
    op.create_unique_constraint('uq_user_email', 'user', ['email'])

def downgrade() -> None:
    op.drop_constraint('uq_user_email', 'user', type_='unique')
```

## Rollback Operations

### Rollback One Migration

```bash
uv run alembic downgrade -1
```

### Rollback to Specific Version

```bash
uv run alembic downgrade abc123
```

### Rollback All Migrations

```bash
uv run alembic downgrade base
```

## Data Migrations

### Insert Data

```python
from alembic import op
from sqlalchemy import table, column, String, Integer

def upgrade() -> None:
    # Define table structure for data operations
    task_table = table('task',
        column('id', Integer),
        column('title', String),
        column('is_completed', Boolean)
    )

    # Insert default data
    op.bulk_insert(task_table, [
        {'title': 'Welcome Task', 'is_completed': False},
        {'title': 'Tutorial Complete', 'is_completed': True},
    ])

def downgrade() -> None:
    op.execute("DELETE FROM task WHERE title IN ('Welcome Task', 'Tutorial Complete')")
```

### Update Data

```python
def upgrade() -> None:
    # Update existing data
    op.execute("""
        UPDATE task
        SET priority = 'medium'
        WHERE priority IS NULL
    """)

def downgrade() -> None:
    op.execute("""
        UPDATE task
        SET priority = NULL
        WHERE priority = 'medium'
    """)
```

### Complex Data Migration

```python
from sqlalchemy.orm import Session
from sqlalchemy import create_engine

def upgrade() -> None:
    # Get connection from Alembic
    bind = op.get_bind()
    session = Session(bind=bind)

    # Perform complex data transformation
    tasks = session.execute("SELECT id, old_field FROM task").fetchall()
    for task in tasks:
        new_value = transform_data(task.old_field)
        session.execute(
            "UPDATE task SET new_field = :val WHERE id = :id",
            {"val": new_value, "id": task.id}
        )

    session.commit()

def downgrade() -> None:
    # Reverse transformation
    pass
```

## Best Practices

1. **Review auto-generated migrations**: Always check before applying
2. **Test migrations**: Run on development database first
3. **Write downgrade functions**: Enable rollback if needed
4. **One logical change per migration**: Keep migrations focused
5. **Never edit applied migrations**: Create new migration to fix issues
6. **Backup before migrating**: In production environments
7. **Use transactions**: Migrations run in transactions by default
8. **Add data with care**: Consider existing records
9. **Test rollbacks**: Ensure downgrade functions work
10. **Version control**: Commit migration files with code changes

## Troubleshooting

### Migration conflicts
```bash
# If multiple branches create migrations, merge with:
uv run alembic merge heads -m "Merge migrations"
```

### Reset migrations
```bash
# Drop all tables and rerun migrations
uv run alembic downgrade base
uv run alembic upgrade head
```

### Stamp database
```bash
# Mark database as at specific version without running migrations
uv run alembic stamp head
```
