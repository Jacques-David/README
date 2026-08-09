# Main Application

from auth import login, logout

def main():
    print("Starting application...")
    user = login("testuser", "password")
    print(f"User logged in: {user}")

if __name__ == "__main__":
    main()