
import tkinter as tk
from database import create_tables
from login import open_login


def main():

    # Initialize database and tables
    create_tables()

    # Create application window
    root = tk.Tk()

    # Open administrator login
    open_login(root)

    # Start application
    root.mainloop()


if __name__ == "__main__":
    main()
    
