from tkinter import *
from tkinter import messagebox
import database

class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success # Callback function to open HMS
        self.root.title("Hospital System - Login")
        self.root.geometry("400x300")
        self.root.configure(bg="#f0f0f0")

        self.user_var = StringVar()
        self.pass_var = StringVar()

        # UI Elements
        Label(root, text="Hospital Login", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=20)
        
        Frame(root, height=2, bd=1, relief=SUNKEN).pack(fill=X, padx=20, pady=5)

        Label(root, text="Username", bg="#f0f0f0").pack()
        Entry(root, textvariable=self.user_var).pack(pady=5)

        Label(root, text="Password", bg="#f0f0f0").pack()
        Entry(root, textvariable=self.pass_var, show="*").pack(pady=5)

        Button(root, text="Login", command=self.login_action, bg="#3498db", fg="white", width=15).pack(pady=20)

    def login_action(self):
        user = database.verify_user(self.user_var.get(), self.pass_var.get())
        if user:
            self.on_success() # Call the function to launch main app
        else:
            messagebox.showerror("Error", "Invalid Username or Password")