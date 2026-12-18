"""
PostgreSQL Database Setup and Verification Script
This script will:
1. Test connection to PostgreSQL
2. Create database if it doesn't exist
3. Create all tables
"""

import sys
from sqlalchemy import create_engine, text, inspect
from database_config import POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, POSTGRES_DRIVER

def test_postgres_connection():
    """Test if PostgreSQL server is accessible"""
    print("=" * 60)
    print("TESTING POSTGRESQL CONNECTION")
    print("=" * 60)
    
    # First, connect to default 'postgres' database to test connection
    try:
        default_url = f"{POSTGRES_DRIVER}://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/postgres"
        engine = create_engine(default_url)
        
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            print(f"✓ PostgreSQL Connection Successful!")
            print(f"  Version: {version[:50]}...")
            return True
    except Exception as e:
        print(f"✗ PostgreSQL Connection Failed!")
        print(f"  Error: {e}")
        print("\nPossible issues:")
        print("  1. PostgreSQL is not running")
        print("  2. Wrong username/password")
        print("  3. Wrong host/port")
        print("  4. PostgreSQL not installed")
        return False

def check_database_exists():
    """Check if the target database exists"""
    print("\n" + "=" * 60)
    print("CHECKING DATABASE")
    print("=" * 60)
    
    try:
        default_url = f"{POSTGRES_DRIVER}://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/postgres"
        engine = create_engine(default_url)
        
        with engine.connect() as conn:
            # Set isolation level for database creation
            conn.execution_options(isolation_level="AUTOCOMMIT")
            
            # Check if database exists
            result = conn.execute(
                text(f"SELECT 1 FROM pg_database WHERE datname = '{POSTGRES_DB}'")
            )
            exists = result.fetchone() is not None
            
            if exists:
                print(f"✓ Database '{POSTGRES_DB}' exists")
                return True
            else:
                print(f"✗ Database '{POSTGRES_DB}' does not exist")
                return False
                
    except Exception as e:
        print(f"✗ Error checking database: {e}")
        return False

def create_database():
    """Create the database if it doesn't exist"""
    print("\n" + "=" * 60)
    print("CREATING DATABASE")
    print("=" * 60)
    
    try:
        default_url = f"{POSTGRES_DRIVER}://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/postgres"
        engine = create_engine(default_url, isolation_level="AUTOCOMMIT")
        
        with engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE {POSTGRES_DB}"))
            print(f"✓ Database '{POSTGRES_DB}' created successfully!")
            return True
            
    except Exception as e:
        print(f"✗ Error creating database: {e}")
        return False

def create_tables():
    """Create all tables in the database"""
    print("\n" + "=" * 60)
    print("CREATING TABLES")
    print("=" * 60)
    
    try:
        from database import engine, Base
        from models import Users, Todos
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        
        # Verify tables were created
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        print(f"✓ Tables created successfully!")
        print(f"  Tables in database: {tables}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error creating tables: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("\n")
    print("=" * 60)
    print("  POSTGRESQL SETUP FOR FASTAPI TODO APPLICATION")
    print("=" * 60)
    print(f"\nConfiguration:")
    print(f"  Host: {POSTGRES_HOST}:{POSTGRES_PORT}")
    print(f"  User: {POSTGRES_USER}")
    print(f"  Database: {POSTGRES_DB}")
    print()
    
    # Step 1: Test connection
    if not test_postgres_connection():
        print("\n" + "=" * 60)
        print("SETUP FAILED: Cannot connect to PostgreSQL")
        print("=" * 60)
        print("\nPlease fix the connection issues and try again.")
        return False
    
    # Step 2: Check if database exists
    if not check_database_exists():
        # Step 3: Create database if it doesn't exist
        response = input(f"\nDo you want to create the database '{POSTGRES_DB}'? (y/n): ")
        if response.lower() == 'y':
            if not create_database():
                print("\nSETUP FAILED: Could not create database")
                return False
        else:
            print("\nSETUP CANCELLED: Database creation declined")
            return False
    
    # Step 4: Create tables
    if not create_tables():
        print("\n" + "=" * 60)
        print("SETUP FAILED: Could not create tables")
        print("=" * 60)
        return False
    
    # Success!
    print("\n" + "=" * 60)
    print("✓✓✓ SETUP COMPLETED SUCCESSFULLY! ✓✓✓")
    print("=" * 60)
    print("\nYour FastAPI application is ready to use with PostgreSQL!")
    print(f"\nYou can now:")
    print(f"  1. Start your FastAPI server")
    print(f"  2. Check tables in pgAdmin: {POSTGRES_DB}")
    print(f"  3. Create users and todos via the API")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
    
    input("\nPress Enter to exit...")
