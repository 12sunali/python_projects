# gui.py
import tkinter as tk
import threading
from main import process_command, speak

class AssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Desktop Assistant")
        self.root.geometry("650x550")
        self.root.configure(bg="#101820")

        # Title label
        title = tk.Label(root, text="🎙️ AI Desktop Assistant", font=("Helvetica", 18, "bold"), bg="#101820", fg="#FEE715")
        title.pack(pady=10)

        # Chat display area with scroll
        self.chat_window = tk.Text(root, bg="#1B1B1B", fg="#FFFFFF", font=("Arial", 12), wrap=tk.WORD)
        self.chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.chat_window.insert(tk.END, "Assistant ready! Type a command below...\n\n")
        self.chat_window.configure(state=tk.DISABLED)

        # Input frame (for entry + buttons)
        frame = tk.Frame(root, bg="#101820")
        frame.pack(pady=5)

        self.entry = tk.Entry(frame, font=("Arial", 13), bg="#282828", fg="#FFFFFF", width=45)
        self.entry.pack(side=tk.LEFT, padx=(10,5))
        self.entry.bind("<Return>", self.on_enter_pressed)

        send_btn = tk.Button(frame, text="Send", font=("Arial", 12, "bold"), bg="#FEE715", fg="#101820", command=self.on_enter_pressed)
        send_btn.pack(side=tk.LEFT, padx=5)

        quit_btn = tk.Button(frame, text="Exit", font=("Arial", 12, "bold"), bg="#E74C3C", fg="white", command=root.quit)
        quit_btn.pack(side=tk.LEFT, padx=5)

    def add_message(self, text):
        self.chat_window.configure(state=tk.NORMAL)
        self.chat_window.insert(tk.END, text + "\n")
        self.chat_window.configure(state=tk.DISABLED)
        self.chat_window.see(tk.END)

    def on_enter_pressed(self, event=None):
        user_input = self.entry.get().strip()
        if not user_input:
            return
        self.add_message(f"🧑 You: {user_input}")
        self.entry.delete(0, tk.END)
        threading.Thread(target=self.run_command, args=(user_input,), daemon=True).start()

    def run_command(self, command):
        response = process_command(command)
        if response:
            self.add_message(f"🤖 Assistant: {response}")
        else:
            self.add_message("🤖 Assistant executed your command.")
        speak("Task completed")

if __name__ == "__main__":
    print("Starting GUI...")
    root = tk.Tk()
    app = AssistantGUI(root)
    print("GUI initialized...")
    root.mainloop()
