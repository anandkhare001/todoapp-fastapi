"""
Database Configuration Helper
Easily switch between SQLite and PostgreSQL
"""

# ==================== CONFIGURATION ====================
# Set this to 'sqlite' or 'postgresql'
DATABASE_TYPE = 'postgresql'

# PostgreSQL Settings (update with your credentials)
POSTGRES_USER = 'postgres'
POSTGRES_PASSWORD = 'password'  # Your PostgreSQL password
POSTGRES_HOST = 'localhost'
POSTGRES_PORT = '5432'
POSTGRES_DB = 'TodoApplicationDatabase'  # Your database name

# PostgreSQL Driver (psycopg3 or psycopg2)
# Use 'postgresql+psycopg' for psycopg3 (newer)
# Use 'postgresql+psycopg2' for psycopg2 (older but more stable)
POSTGRES_DRIVER = 'postgresql+psycopg2'  # Changed to psycopg2 (you already have this installed)

# SQLite Settings
SQLITE_FILE = 'todosapp.db'

# ==================== DO NOT EDIT BELOW ====================

def get_database_url():
    """Returns the appropriate database URL based on configuration"""
    if DATABASE_TYPE == 'postgresql':
        return f"{POSTGRES_DRIVER}://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    elif DATABASE_TYPE == 'sqlite':
        return f"sqlite:///./{SQLITE_FILE}"
    else:
        raise ValueError(f"Invalid DATABASE_TYPE: {DATABASE_TYPE}. Must be 'sqlite' or 'postgresql'")

def get_connect_args():
    """Returns connection arguments based on database type"""
    if DATABASE_TYPE == 'sqlite':
        return {"check_same_thread": False}
    return {}

# Print current configuration
if __name__ == "__main__":
    print("=" * 60)
    print("DATABASE CONFIGURATION")
    print("=" * 60)
    print(f"Database Type: {DATABASE_TYPE}")
    print(f"Database URL: {get_database_url()}")
    print("=" * 60)
