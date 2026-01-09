#!/usr/bin/env python3
"""
Initialize database and create all tables.

Usage:
    python scripts/init_db.py [--database-url DATABASE_URL]

Examples:
    python scripts/init_db.py
    python scripts/init_db.py --database-url sqlite:///test.db
    python scripts/init_db.py --database-url postgresql://user:pass@localhost/dbname
"""

import argparse
import sys
from pathlib import Path

# Add project root to path to import app modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from sqlmodel import SQLModel, create_engine


def init_database(database_url: str = "sqlite:///./database.db"):
    """
    Initialize database and create all tables.

    Args:
        database_url: Database connection URL
    """
    print(f"Initializing database: {database_url}")

    # Create engine
    engine = create_engine(database_url, echo=True)

    # Create all tables
    SQLModel.metadata.create_all(engine)

    print("✅ Database initialized successfully!")
    print(f"   Tables created: {', '.join(SQLModel.metadata.tables.keys())}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Initialize database and create all tables"
    )
    parser.add_argument(
        "--database-url",
        default="sqlite:///./database.db",
        help="Database connection URL (default: sqlite:///./database.db)"
    )

    args = parser.parse_args()

    try:
        init_database(args.database_url)
    except Exception as e:
        print(f"❌ Error initializing database: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
