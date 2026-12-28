import json
import threading
import tkinter as tk
from pathlib import Path

from listen import listen
from main import clean, find_command, execute


def load_colors():
    path = Path.home() / ".local/state/caelestia/scheme.json"
    data = json.loads(path.read_text())
    return {name: "#" + value for name, value in data["colours"].items()}


def run(text):
    command = find_command(text)
    if command is None:
        status.config(text=f"Не знаю такої команди: {text}")
    else:
        execute(command)
        status.config(text=f"Виконую: {text}")


def on_enter(event):
    run(clean(entry.get()))
    entry.delete(0, tk.END)


def record():
    run(clean(listen()))
    button.config(state="normal")


def on_mic():
    status.config(text="Говори...")
    button.config(state="disabled")  # щоб не запустити два записи одразу
    threading.Thread(target=record, daemon=True).start()


colors = load_colors()
FONT = ("Rubik", 12)

root = tk.Tk(className="assistant")
root.title("MyAssistant")
root.geometry("400x200")
root.configure(bg=colors["surface"])
root.bind("<Escape>", lambda event: root.destroy())

entry = tk.Entry(
    root, width=32, font=FONT, justify="center",
    bg=colors["surfaceContainerHigh"], fg=colors["onSurface"],
    insertbackground=colors["primary"],
    relief="flat", highlightthickness=2,
    highlightbackground=colors["outlineVariant"],
    highlightcolor=colors["primary"],
)
entry.pack(pady=(24, 10), ipady=8)
entry.bind("<Return>", on_enter)
entry.focus()

status = tk.Label(
    root, text="Напиши команду", font=("Rubik", 10),
    bg=colors["surface"], fg=colors["onSurfaceVariant"],
)
status.pack()

button = tk.Button(
    root, text="🎤 Сказати", command=on_mic, font=FONT,
    bg=colors["primary"], fg=colors["onPrimary"],
    activebackground=colors["primaryContainer"],
    activeforeground=colors["onPrimaryContainer"],
    relief="flat", borderwidth=0, highlightthickness=0,
    padx=20, pady=6, cursor="hand2",
)
button.pack(pady=14)

root.mainloop()