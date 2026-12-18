"""
Debug script to check database configuration
"""
import sys
import os

print("=" * 50)
print("DATABASE CONFIGURATION DEBUG")
print("=" * 50)
print(f"Current working directory: {os.getcwd()}")
print(f"Python path: {sys.path}")
print("=" * 50)

try:
    from database import SQLALCHEMY_DATABASE_URL, engine
    print(f"[OK] Successfully imported database module")
    print(f"Database URL: {SQLALCHEMY_DATABASE_URL}")
    print(f"Engine: {engine}")
    print(f"Engine URL: {engine.url}")
    print(f"Dialect: {engine.dialect.name}")
except Exception as e:
    print(f"[ERROR] Error importing database: {e}")
    import traceback
    traceback.print_exc()

print("=" * 50)

try:
    from models import Users, Todos
    print(f"[OK] Successfully imported models")
except Exception as e:
    print(f"[ERROR] Error importing models: {e}")
    import traceback
    traceback.print_exc()

print("=" * 50)
print("If you see SQLite dialect above, configuration is correct!")
print("If you see PostgreSQL dialect, there's a configuration issue.")
print("=" * 50)
