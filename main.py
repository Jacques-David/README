# Main Application

# Import both authentication and logging modules
from auth import login, logout
from logger import log, error

def main():
    log("Application starting")

    # Authentication
    user = login("testuser", "password")
    log(f"User logged in: {user}")

    log("Application running")

    # Application logic here...

    log("Application shutting down")
    return True

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        error(f"Application failed: {e}")