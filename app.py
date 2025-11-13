import tkinter as tk
from tkinter import messagebox
import json
import os
import threading
import time  

from Twitter_tweet_handler import run_twitter_logic
from Youtube_cmnts_handler import run_youtube_logic
from Img_2_text_OCR import run_image_logic

USER_FILE = "users.json"

def load_users():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, 'w') as f:
            json.dump({}, f)
    with open(USER_FILE, 'r') as f:
        return json.load(f)

def save_users(users):
    with open(USER_FILE, 'w') as f:
        json.dump(users, f, indent=4)

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Login & Signup App")
        self.root.geometry("700x400")
        self.users = load_users()
        self.create_login_frame()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_frame(self):
        self.clear_window()
        tk.Label(self.root, text="Login", font=("Helvetica", 20)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.login_username = tk.Entry(self.root)
        self.login_username.pack()

        tk.Label(self.root, text="Password").pack()
        self.login_password = tk.Entry(self.root, show="*")
        self.login_password.pack()

        tk.Button(self.root, text="Login", command=self.login_user, bg="#4CAF50", fg="white").pack(pady=10)
        tk.Button(self.root, text="Go to Signup", command=self.create_signup_frame).pack()

    def create_signup_frame(self):
        self.clear_window()
        tk.Label(self.root, text="Signup", font=("Helvetica", 20)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.signup_username = tk.Entry(self.root)
        self.signup_username.pack()

        tk.Label(self.root, text="Password").pack()
        self.signup_password = tk.Entry(self.root, show="*")
        self.signup_password.pack()

        tk.Button(self.root, text="Signup", command=self.signup_user, bg="#2196F3", fg="white").pack(pady=10)
        tk.Button(self.root, text="Back to Login", command=self.create_login_frame).pack()

    def login_user(self):
        username = self.login_username.get().strip()
        password = self.login_password.get().strip()

        if username in self.users and self.users[username] == password:
            self.show_dashboard(username)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def signup_user(self):
        username = self.signup_username.get().strip()
        password = self.signup_password.get().strip()

        if not username or not password:
            messagebox.showwarning("Input Error", "Please fill out all fields.")
            return

        if username in self.users:
            messagebox.showerror("Signup Failed", "Username already exists.")
        else:
            self.users[username] = password
            save_users(self.users)
            messagebox.showinfo("Signup Successful", "You can now log in.")
            self.create_login_frame()

    def show_dashboard(self, username):
        self.clear_window()

        # Left frame
        left_frame = tk.Frame(self.root, width=200, bg="#f0f0f0")
        left_frame.pack(side="left", fill="y")

        tk.Label(left_frame, text=f"Welcome, {username}", font=("Helvetica", 14), bg="#f0f0f0").pack(pady=10)
        tk.Button(left_frame, text="Run Model on Twitter", command=self.run_twitter, bg="#1DA1F2", fg="white").pack(pady=10)
        tk.Button(left_frame, text="Run Model on YouTube", command=self.run_youtube, bg="#FF0000", fg="white").pack(pady=10)
        tk.Button(left_frame, text="Run Model on Image", command=self.run_img_ocr, bg="#15F883", fg="white").pack(pady=10)
        tk.Button(left_frame, text="Logout", command=self.create_login_frame, bg="red", fg="white").pack(pady=20)

        # Right frame
        self.right_frame = tk.Frame(self.root)
        self.right_frame.pack(side="right", fill="both", expand=True)

        self.output_box = tk.Text(self.right_frame, wrap="word", font=("Courier", 10))
        self.output_box.pack(expand=True, fill="both", padx=10, pady=10)

    def write_output(self, text):
        self.output_box.insert(tk.END, text + '\n')
        self.output_box.see(tk.END)

    
    def run_twitter(self):
        self.output_box.delete('1.0', tk.END)
        threading.Thread(target=lambda: run_twitter_logic(self.write_output), daemon=True).start()

    def run_youtube(self):
        self.output_box.delete('1.0', tk.END)
        threading.Thread(target=lambda: run_youtube_logic(self.write_output), daemon=True).start()

    def run_img_ocr(self):
        self.output_box.delete('1.0', tk.END)
        threading.Thread(target=lambda: run_image_logic(self.write_output), daemon=True).start()

    def twitter_logic(self):
        for i in range(1, 6):
            self.write_output(f"Fetching tweet {i}...")
            time.sleep(1)
        self.write_output("Twitter code execution complete.")

    def youtube_logic(self):
        for i in range(1, 6):
            self.write_output(f"Analyzing YouTube comment {i}...")
            time.sleep(1)
        self.write_output("YouTube code execution complete.")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
