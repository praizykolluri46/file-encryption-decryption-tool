import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from batch_processor import batch_encrypt, batch_decrypt

class FileEncryptApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("File Encryption-Decryption Tool")
        self.geometry("600x540")  
        self.config(bg="#8fd694")

        self.files = []

        # Colors
        self.bg_color = "#8fd694"
        self.entry_bg = "white"
        self.button_bg = "#2e8b57"
        self.accent_color = "#1e6f46"
        self.text_color = "#054d29"

        # Title
        tk.Label(
            self,
            text="🔐 File Encryption - Decryption Tool",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(pady=10)

        # Select Files Button
        tk.Button(
            self,
            text="Select Files",
            command=self.select_files,
            bg=self.button_bg,
            fg="white",
            activebackground=self.accent_color,
            relief="raised",
            font=("Arial", 11, "bold")
        ).pack(pady=5)

        # File list
        self.listbox = tk.Listbox(
            self,
            height=8,
            width=70,
            bg=self.entry_bg,
            fg="black",
            selectbackground="#00cc88",
            selectforeground="white",
            relief="groove"
        )
        self.listbox.pack(pady=5)

        # Password Entry
        tk.Label(
            self,
            text="Password:",
            bg=self.bg_color,
            fg=self.text_color,
            font=("Arial", 11, "bold")
        ).pack()
        self.password_entry = tk.Entry(
            self,
            show="*",
            width=40,
            bg=self.entry_bg,
            fg="black",
            insertbackground="black",
            relief="groove"
        )
        self.password_entry.pack(pady=5)

        # Encrypt / Decrypt Options
        self.mode = tk.StringVar(value="encrypt")
        mode_frame = tk.Frame(self, bg=self.bg_color)
        mode_frame.pack(pady=5)

        tk.Radiobutton(
            mode_frame,
            text="Encrypt",
            variable=self.mode,
            value="encrypt",
            bg=self.bg_color,
            fg=self.text_color,
            selectcolor="#6dd98f",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=5
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            mode_frame,
            text="Decrypt",
            variable=self.mode,
            value="decrypt",
            bg=self.bg_color,
            fg=self.text_color,
            selectcolor="#6dd98f",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=5
        ).pack(side="left", padx=10)

        # Overwrite checkbox
        self.overwrite_var = tk.BooleanVar()
        tk.Checkbutton(
            self,
            text="Overwrite original files",
            variable=self.overwrite_var,
            bg=self.bg_color,
            fg=self.text_color,
            selectcolor="#6dd98f",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=5
        ).pack(pady=5)

        # Start button
        tk.Button(
            self,
            text="Start",
            command=self.start_process,
            bg=self.accent_color,
            fg="white",
            font=("Arial", 13, "bold"),
            activebackground="#145c36",
            width=15,
            relief="raised"
        ).pack(pady=10)

        # Status label
        self.status_label = tk.Label(
            self,
            text="",
            fg=self.text_color,
            bg=self.bg_color,
            font=("Arial", 11, "italic")
        )
        self.status_label.pack(pady=(5, 10))

        # Progress bar
        self.progress = ttk.Progressbar(
            self,
            orient="horizontal",
            length=500,
            mode="determinate"
        )
        self.progress.pack(pady=(0, 10))

        # Signature label – your name (visible at bottom)
        self.signature_label = tk.Label(
            self,
            text=" Developed by Praizy Kolluri ",
            bg=self.bg_color,
            fg="black",
            font=("Arial", 12, "bold")
        )
        self.signature_label.pack(side="bottom", fill="x", pady=(5, 10))

    # File selection
    def select_files(self):
        files = filedialog.askopenfilenames(title="Select Files")
        if files:
            self.files = list(files)
            self.listbox.delete(0, tk.END)
            for file in files:
                self.listbox.insert(tk.END, file)

    # Start encryption/decryption with progress
    def start_process(self):
        if not self.files:
            messagebox.showwarning("No Files", "Please select files to process.")
            return
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("No Password", "Please enter a password.")
            return
        overwrite = self.overwrite_var.get()

        self.progress["value"] = 0
        self.progress["maximum"] = len(self.files)
        self.update_idletasks()

        try:
            for idx, file in enumerate(self.files):
                if self.mode.get() == "encrypt":
                    batch_encrypt([file], password, overwrite=overwrite)
                else:
                    batch_decrypt([file], password, overwrite=overwrite)

                # Update progress
                self.progress["value"] = idx + 1
                self.status_label.config(text=f"Processing file {idx + 1} of {len(self.files)}...")
                self.update_idletasks()

            self.status_label.config(text="✅ Process completed successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Run the app
if __name__ == "__main__":
    app = FileEncryptApp()
    app.mainloop()










