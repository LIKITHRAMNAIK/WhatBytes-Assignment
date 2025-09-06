#!/usr/bin/env python
"""
Migration runner script for Healthcare Backend
"""
import os
import sys
import subprocess


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False


def main():
    """Main migration function"""
    print("🏥 Healthcare Backend - Database Migration")
    print("=" * 50)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found. Please create it from env_example.txt first.")
        return False
    
    # Determine the correct Python and pip paths
    if sys.platform == 'win32':
        python_cmd = 'python'
        if os.path.exists('venv'):
            python_cmd = 'venv\\Scripts\\python'
    else:
        python_cmd = 'python3'
        if os.path.exists('venv'):
            python_cmd = 'venv/bin/python'
    
    # Run makemigrations
    if not run_command(f'{python_cmd} manage.py makemigrations', 'Creating migrations'):
        return False
    
    # Run migrate
    if not run_command(f'{python_cmd} manage.py migrate', 'Running migrations'):
        return False
    
    print("\n" + "=" * 50)
    print("🎉 Database migrations completed successfully!")
    print("\nNext steps:")
    print("1. Create a superuser: python manage.py createsuperuser")
    print("2. Run the server: python manage.py runserver")
    print("3. Test the API: python test_api.py")


if __name__ == '__main__':
    main()
