"""
Database Flush Script for eNivaran
This script will clear all user data and reset the database to a fresh state.
WARNING: This will delete ALL users, complaints, and related data!
"""

import sqlite3
import os

# Database file path
DB_FILE = 'enivaran.db'

def flush_database():
    """Flush all data from the database and reset sequences"""
    
    if not os.path.exists(DB_FILE):
        print(f"❌ Database file '{DB_FILE}' not found!")
        return
    
    print(f"⚠️  WARNING: This will DELETE ALL DATA from {DB_FILE}")
    confirmation = input("Type 'FLUSH' to confirm: ")
    
    if confirmation != 'FLUSH':
        print("❌ Operation cancelled.")
        return
    
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Disable foreign key constraints temporarily
        cursor.execute('PRAGMA foreign_keys = OFF')
        
        print("\n🗑️  Flushing database tables...")
        
        # Get all table names
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        tables = cursor.fetchall()
        
        # Delete all data from each table
        for table in tables:
            table_name = table[0]
            print(f"   Clearing table: {table_name}")
            cursor.execute(f'DELETE FROM {table_name}')
        
        # Reset auto-increment sequences
        cursor.execute('DELETE FROM sqlite_sequence')
        
        # Re-enable foreign key constraints
        cursor.execute('PRAGMA foreign_keys = ON')
        
        conn.commit()
        print("\n✅ Database flushed successfully!")
        print(f"   All tables cleared and sequences reset.")
        
        # Show table count
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        table_count = cursor.fetchone()[0]
        print(f"   Total tables: {table_count}")
        
    except sqlite3.Error as e:
        print(f"\n❌ Database error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    flush_database()
