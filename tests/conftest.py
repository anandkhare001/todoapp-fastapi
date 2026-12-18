"""
Pytest configuration file
This file is automatically loaded by pytest before running tests
"""
import sys
import os

# Add parent directory (TodoApp) to Python path
# This allows tests to import modules using absolute imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
