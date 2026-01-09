#!/usr/bin/env python3
"""
Create sample data for testing and development.

Usage:
    python scripts/create_sample_data.py [--database-url DATABASE_URL] [--count COUNT]

Examples:
    python scripts/create_sample_data.py
    python scripts/create_sample_data.py --count 20
    python scripts/create_sample_data.py --database-url postgresql://user:pass@localhost/dbname
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random

# Add project root to path to import app modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from sqlmodel import Session, create_engine, select


def create_sample_data(database_url: str = "sqlite:///./database.db", count: int = 10):
    """
    Create sample data for testing.

    This function creates sample users and tasks. Customize based on your models.

    Args:
        database_url: Database connection URL
        count: Number of sample records to create per model
    """
    print(f"Creating sample data in: {database_url}")
    print(f"Creating {count} records per model...")

    # Create engine and session
    engine = create_engine(database_url, echo=False)

    with Session(engine) as session:
        # Import your models here
        # from app.models import User, Task

        # Example: Create sample users
        print("\n📝 Creating sample users...")
        users = []
        for i in range(count):
            # Customize based on your User model
            # user = User(
            #     username=f"user{i+1}",
            #     email=f"user{i+1}@example.com"
            # )
            # users.append(user)
            pass

        # session.add_all(users)
        # session.commit()
        # print(f"✅ Created {len(users)} users")

        # Example: Create sample tasks
        print("\n📝 Creating sample tasks...")
        tasks = []
        priorities = ["low", "medium", "high"]
        statuses = [True, False]

        for i in range(count):
            # Customize based on your Task model
            # task = Task(
            #     title=f"Task {i+1}: Complete project milestone",
            #     description=f"Description for task {i+1}",
            #     is_completed=random.choice(statuses),
            #     priority=random.choice(priorities),
            #     user_id=random.choice(users).id if users else None,
            #     created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
            # )
            # tasks.append(task)
            pass

        # session.add_all(tasks)
        # session.commit()
        # print(f"✅ Created {len(tasks)} tasks")

        print("\n✅ Sample data created successfully!")

        # Print summary
        # user_count = session.exec(select(User)).all()
        # task_count = session.exec(select(Task)).all()
        # print(f"\n📊 Database Summary:")
        # print(f"   Users: {len(user_count)}")
        # print(f"   Tasks: {len(task_count)}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Create sample data for testing"
    )
    parser.add_argument(
        "--database-url",
        default="sqlite:///./database.db",
        help="Database connection URL (default: sqlite:///./database.db)"
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="Number of records to create per model (default: 10)"
    )

    args = parser.parse_args()

    try:
        create_sample_data(args.database_url, args.count)
    except Exception as e:
        print(f"❌ Error creating sample data: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
