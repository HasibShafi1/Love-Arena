import subprocess
import os

def launch_game():
    # Base directory where this run script is located
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the completely isolated virtual environment python executable
    venv_python = os.path.join(base_dir, "venv", "Scripts", "python.exe")
    
    # Path to the actual game code inside the venv
    main_script = os.path.join(base_dir, "venv", "ArenaShooter", "main.py")
    
    print("Launching the 2D PyOpenGL Arena Shooter...")
    print(f"Using isolated Python Context: {venv_python}")
    
    # Run the game using the isolated venv executable
    try:
        subprocess.run([venv_python, main_script], check=True)
    except FileNotFoundError:
        print("Error: Could not find the virtual environment or the main script.")
        print("Ensure 'venv' and 'venv\\ArenaShooter\\main.py' exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    launch_game()
