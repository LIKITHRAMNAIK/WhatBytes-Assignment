#!/usr/bin/env python
"""
Setup script for Healthcare Backend Django project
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
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False


def main():
    """Main setup function"""
    print("🏥 Healthcare Backend Setup")
    print("=" * 50)
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("Creating virtual environment...")
        if not run_command('python -m venv venv', 'Virtual environment creation'):
            return False
    
    # Activate virtual environment and install dependencies
    if sys.platform == 'win32':
        activate_cmd = 'venv\\Scripts\\activate'
        pip_cmd = 'venv\\Scripts\\pip'
    else:
        activate_cmd = 'source venv/bin/activate'
        pip_cmd = 'venv/bin/pip'
    
    # Install requirements
    if not run_command(f'{pip_cmd} install -r requirements.txt', 'Installing dependencies'):
        return False
    
    # Create .env file if it doesn't exist
    if not os.path.exists('.env'):
        print("\nCreating .env file from template...")
        with open('env_example.txt', 'r') as f:
            env_content = f.read()
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ .env file created. Please update it with your database credentials.")
    
    # Run migrations
    if not run_command(f'{activate_cmd} && python manage.py makemigrations', 'Creating migrations'):
        return False
    
    if not run_command(f'{activate_cmd} && python manage.py migrate', 'Running migrations'):
        return False
    
    # Create superuser
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update your .env file with correct database credentials")
    print("2. Create a superuser: python manage.py createsuperuser")
    print("3. Run the server: python manage.py runserver")
    print("4. Access admin panel at: http://127.0.0.1:8000/admin/")
    print("5. API endpoints are available at: http://127.0.0.1:8000/api/")


if __name__ == '__main__':
    main()
