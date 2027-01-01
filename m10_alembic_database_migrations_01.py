#Alembic & Why Migrations Matter
pip install alembic
alembic --help
#Alembic
# Schema Versioning: A lightweight database migration tool built specifically for SQLAlchemy projects.
# alembic_version Table: Tracks the exact applied revision ID inside a dedicated database table.

#Why Base.metadata.create_all() Fails in Real Projects
# Never rely on Base.metadata.create_all() in production!
# Instead, track incremental changes with Alembic:
op.add_column("students", sa.Column("phone", sa.String(20)))

#End-to-End Folder Structure & Initialization
#alembic.ini: Top-level configuration file defining script locations, logging, and DB settings.
#alembic/env.py: Python runtime script that loads your app's models, DB URL, and runs migrations.
#alembic/versions/: Stores every sequential migration script (committed to Git alongside app code).
student_api/
├── alembic/
│   ├── versions/
│   │   ├── 001_initial_tables.py
│   │   └── 002_add_phone_column.py
│   ├── env.py
│   └── script.py.mako
├── app/
│   ├── database.py      # Base & engine
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   └── main.py          # FastAPI routes
├── .env                 # DATABASE_URL secret
└── alembic.ini


#Dynamic DB URLs with .env & env.py
# alembic.ini (keep credentials out of this file)
sqlalchemy.url = driver://user:pass@localhost/dbname

#Connecting Metadata & Settings in env.py
from app.database import Base
from app.config import settings
from app import models  # registers all tables

#Override Config: config.set_main_option('sqlalchemy.url', settings.DATABASE_URL).
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)
#Import All Models: Import app.models so Base.metadata registers every table.
target_metadata = Base.metadata

#Constraint Naming Conventions in Base
For example, Please make reffer to slide


#Constraint Naming Conventions in Base
#Generate draft migrations automatically and understand upgrade() vs downgrade().


#revision & down_revision: Links each migration to its parent revision in a linked chain.
revision = "a1b2c3d4e5f6"
down_revision = "9f8e7d6c5b4a"

#upgrade() & downgrade(): Defines forward schema updates and exact reverse steps.
def upgrade():
    op.add_column("students", sa.Column("phone", sa.String(20)))

def downgrade():
    op.drop_column("students", "phone")

#Autogenerate Migrations
alembic revision --autogenerate -m "add phone to students" 

  
