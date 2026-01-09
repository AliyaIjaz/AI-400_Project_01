#!/usr/bin/env python3
"""
Python Learning Environment Setup Script

This script helps students set up their Python development environment
with all necessary tools and configurations.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")


def print_success(text):
    """Print success message"""
    print(f"✓ {text}")


def print_error(text):
    """Print error message"""
    print(f"✗ {text}")


def print_info(text):
    """Print info message"""
    print(f"ℹ {text}")


def check_python_version():
    """Check if Python version meets requirements"""
    print_header("Checking Python Version")

    version = sys.version_info
    python_version = f"{version.major}.{version.minor}.{version.micro}"

    print(f"Current Python version: {python_version}")

    if version.major >= 3 and version.minor >= 8:
        print_success("Python version is compatible!")
        return True
    else:
        print_error("Python 3.8 or higher is required!")
        print_info("Please upgrade your Python installation")
        return False


def check_pip():
    """Check if pip is installed"""
    print_header("Checking pip Installation")

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True
        )
        print_success(f"pip is installed: {result.stdout.strip()}")
        return True
    except Exception as e:
        print_error(f"pip is not properly installed: {e}")
        return False


def create_virtual_environment(venv_name="python_learning_env"):
    """Create a virtual environment for learning"""
    print_header("Creating Virtual Environment")

    venv_path = Path.home() / venv_name

    if venv_path.exists():
        print_info(f"Virtual environment already exists at: {venv_path}")
        response = input("Do you want to recreate it? (y/n): ")
        if response.lower() != 'y':
            return str(venv_path)

    try:
        print(f"Creating virtual environment at: {venv_path}")
        subprocess.run(
            [sys.executable, "-m", "venv", str(venv_path)],
            check=True
        )
        print_success("Virtual environment created successfully!")

        # Print activation instructions
        print("\nTo activate the virtual environment:")
        if platform.system() == "Windows":
            print(f"  {venv_path}\\Scripts\\activate")
        else:
            print(f"  source {venv_path}/bin/activate")

        return str(venv_path)
    except Exception as e:
        print_error(f"Failed to create virtual environment: {e}")
        return None


def install_essential_packages(venv_path=None):
    """Install essential packages for learning"""
    print_header("Installing Essential Packages")

    # List of essential packages for learning
    packages = [
        "ipython",      # Better interactive Python shell
        "pytest",       # Testing framework
        "black",        # Code formatter
        "flake8",       # Linter
        "mypy",         # Type checker
        "requests",     # HTTP library
    ]

    print("Essential packages to install:")
    for package in packages:
        print(f"  - {package}")

    response = input("\nDo you want to install these packages? (y/n): ")
    if response.lower() != 'y':
        print_info("Skipping package installation")
        return

    # Determine pip command
    if venv_path:
        if platform.system() == "Windows":
            pip_cmd = str(Path(venv_path) / "Scripts" / "pip")
        else:
            pip_cmd = str(Path(venv_path) / "bin" / "pip")
    else:
        pip_cmd = sys.executable + " -m pip"

    # Install each package
    for package in packages:
        try:
            print(f"\nInstalling {package}...")
            subprocess.run(
                f"{pip_cmd} install {package}".split(),
                check=True,
                capture_output=True
            )
            print_success(f"{package} installed successfully")
        except Exception as e:
            print_error(f"Failed to install {package}: {e}")


def create_learning_directory():
    """Create directory structure for learning"""
    print_header("Creating Learning Directory Structure")

    base_dir = Path.home() / "python_learning"

    directories = [
        base_dir / "exercises",
        base_dir / "projects",
        base_dir / "notes",
        base_dir / "sandbox",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print_success(f"Created: {directory}")

    # Create a README file
    readme_path = base_dir / "README.md"
    readme_content = """# Python Learning Directory

This directory is organized to help you with your Python learning journey:

## Directory Structure

- **exercises/**: Practice exercises and solutions
- **projects/**: Complete projects you build while learning
- **notes/**: Your personal notes and code snippets
- **sandbox/**: Experimental code and quick tests

## Getting Started

1. Activate your virtual environment
2. Start with exercises in the `exercises/` folder
3. Take notes in the `notes/` folder
4. Build projects in the `projects/` folder

Happy learning!
"""

    with open(readme_path, 'w') as f:
        f.write(readme_content)

    print_success(f"Created README at: {readme_path}")
    print_info(f"Your learning directory is at: {base_dir}")

    return str(base_dir)


def create_sample_files(learning_dir):
    """Create sample Python files"""
    print_header("Creating Sample Files")

    learning_path = Path(learning_dir)

    # Create a sample exercise file
    exercise_file = learning_path / "exercises" / "first_exercise.py"
    exercise_content = '''"""
Your First Python Exercise

Complete the functions below and run the file to check your answers.
"""

def greet(name):
    """
    Return a greeting for the given name.
    Example: greet("Alice") -> "Hello, Alice!"
    """
    # Your code here
    pass


def is_even(number):
    """
    Return True if number is even, False otherwise.
    Example: is_even(4) -> True, is_even(5) -> False
    """
    # Your code here
    pass


def sum_list(numbers):
    """
    Return the sum of all numbers in the list.
    Example: sum_list([1, 2, 3]) -> 6
    """
    # Your code here
    pass


# Test your functions
if __name__ == "__main__":
    print("Testing greet():", greet("Student"))
    print("Testing is_even(4):", is_even(4))
    print("Testing sum_list([1,2,3]):", sum_list([1, 2, 3]))
'''

    with open(exercise_file, 'w') as f:
        f.write(exercise_content)
    print_success(f"Created sample exercise: {exercise_file}")

    # Create a sandbox file
    sandbox_file = learning_path / "sandbox" / "experiment.py"
    sandbox_content = '''"""
Sandbox for experimenting with Python code

Feel free to write any code here to test ideas!
"""

# Try different Python concepts here
print("Hello from the sandbox!")

# Example: List comprehension
squares = [x**2 for x in range(10)]
print("Squares:", squares)
'''

    with open(sandbox_file, 'w') as f:
        f.write(sandbox_content)
    print_success(f"Created sandbox file: {sandbox_file}")


def print_next_steps():
    """Print instructions for next steps"""
    print_header("Setup Complete!")

    print("Your Python learning environment is ready! Here's what to do next:")
    print("\n1. Activate your virtual environment (see instructions above)")
    print("2. Navigate to your learning directory:")
    print("   cd ~/python_learning")
    print("\n3. Try running the sample exercise:")
    print("   python exercises/first_exercise.py")
    print("\n4. Experiment in the sandbox:")
    print("   python sandbox/experiment.py")
    print("\n5. Start learning and have fun!")

    print("\n" + "=" * 70)
    print("Happy coding! 🐍")
    print("=" * 70 + "\n")


def main():
    """Main setup function"""
    print("\n")
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║     Python Learning Environment Setup                        ║")
    print("║     Preparing your system for Python education               ║")
    print("╚═══════════════════════════════════════════════════════════════╝")

    # Step 1: Check Python version
    if not check_python_version():
        print("\nSetup cannot continue. Please install Python 3.8 or higher.")
        sys.exit(1)

    # Step 2: Check pip
    if not check_pip():
        print("\nSetup cannot continue. Please install pip.")
        sys.exit(1)

    # Step 3: Create virtual environment
    venv_path = create_virtual_environment()

    # Step 4: Install packages
    if venv_path:
        install_essential_packages(venv_path)
    else:
        response = input("\nInstall packages globally? (y/n): ")
        if response.lower() == 'y':
            install_essential_packages()

    # Step 5: Create learning directory
    learning_dir = create_learning_directory()

    # Step 6: Create sample files
    create_sample_files(learning_dir)

    # Step 7: Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nAn unexpected error occurred: {e}")
        sys.exit(1)
