"""
Quick test to verify database configuration
"""

print("=" * 60)
print("DATABASE CONFIGURATION TEST")
print("=" * 60)

try:
    from database_config import DATABASE_TYPE, get_database_url
    print(f"\n[OK] Configuration loaded successfully")
    print(f"  Database Type: {DATABASE_TYPE}")
    print(f"  Database URL: {get_database_url()}")
except Exception as e:
    print(f"\n[ERROR] Configuration error: {e}")
    exit(1)

try:
    from database import engine
    print(f"\n[OK] Database engine created")
    print(f"  Dialect: {engine.dialect.name}")
except Exception as e:
    print(f"\n[ERROR] Engine creation error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

try:
    from models import Users, Todos
    print(f"\n[OK] Models imported successfully")
except Exception as e:
    print(f"\n[ERROR] Models import error: {e}")
    exit(1)

# Try to connect
print(f"\n[INFO] Testing database connection...")
try:
    with engine.connect() as conn:
        print(f"[OK] Database connection successful!")
        
        # Check if tables exist
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        if tables:
            print(f"\n[OK] Tables found in database:")
            for table in tables:
                print(f"    - {table}")
        else:
            print(f"\n[WARNING] No tables found. Run 'py setup_postgres.py' to create tables.")
            
except Exception as e:
    print(f"\n[ERROR] Connection error: {e}")
    print(f"\nIf using PostgreSQL:")
    print(f"  1. Make sure PostgreSQL is running")
    print(f"  2. Check credentials in database_config.py")
    print(f"  3. Verify the database exists in pgAdmin")
    print(f"  4. Run 'py setup_postgres.py' to setup database")
    exit(1)

print("\n" + "=" * 60)
print("[SUCCESS] ALL TESTS PASSED!")
print("=" * 60)
print("\nYour database is configured correctly!")
print("You can now start your FastAPI server.")
print("=" * 60)
