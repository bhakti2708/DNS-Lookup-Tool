import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText
import dns.resolver
import whois
import os
from datetime import datetime

# ----------------------------
# Main Window
# ----------------------------
root = tk.Tk()
root.title("DNS Lookup Tool")
root.geometry("900x650")
root.configure(bg="#1e1e1e")

# ----------------------------
# Title
# ----------------------------
title = tk.Label(
    root,
    text="DNS Lookup Tool",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1e1e1e"
)
title.pack(pady=15)

# ----------------------------
# Domain Input Frame
# ----------------------------
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

label = tk.Label(
    frame,
    text="Enter Domain:",
    font=("Arial", 12),
    fg="white",
    bg="#1e1e1e"
)
label.grid(row=0, column=0, padx=5)

domain_entry = tk.Entry(
    frame,
    width=40,
    font=("Arial", 12)
)
domain_entry.grid(row=0, column=1, padx=5)

# ----------------------------
# Result Box
# ----------------------------
result_box = ScrolledText(
    root,
    width=100,
    height=25,
    font=("Consolas", 10),
    bg="#2d2d2d",
    fg="white"
)
result_box.pack(pady=10)
# ----------------------------
# DNS Lookup Function
# ----------------------------
def lookup():
    print("Lookup button clicked")

    domain = domain_entry.get().strip()

    messagebox.showinfo("Test", f"Domain: {domain}")
    

    if not domain:
        messagebox.showerror("Error", "Please enter a domain.")
        return

    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"DNS Lookup Result for: {domain}\n")
    result_box.insert(tk.END, "=" * 60 + "\n\n")

    records = ["A", "AAAA", "MX", "NS", "CNAME", "TXT"]

    for record in records:
        try:
            answers = dns.resolver.resolve(domain, record)

            result_box.insert(tk.END, f"[{record} Records]\n")

            for answer in answers:
                result_box.insert(tk.END, f"{answer}\n")

            result_box.insert(tk.END, "\n")

        except Exception:
            result_box.insert(tk.END, f"No {record} Record Found\n\n")

    result_box.insert(tk.END, "=" * 60 + "\n")
    result_box.insert(tk.END, "WHOIS Information\n\n")

    try:
        w = whois.whois(domain)

        result_box.insert(tk.END, f"Registrar : {w.registrar}\n")
        result_box.insert(tk.END, f"Creation Date : {w.creation_date}\n")
        result_box.insert(tk.END, f"Expiration Date : {w.expiration_date}\n")

    except Exception:
        result_box.insert(tk.END, "WHOIS data not available.")
        # ----------------------------
# Clear Result
# ----------------------------
def clear_result():
    domain_entry.delete(0, tk.END)
    result_box.delete(1.0, tk.END)

# ----------------------------
# Copy Result
# ----------------------------
def copy_result():
    text = result_box.get(1.0, tk.END)

    if text.strip():
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Copied", "Result copied to clipboard.")

# ----------------------------
# Save Result
# ----------------------------
def save_result():
    text = result_box.get(1.0, tk.END)

    if not text.strip():
        messagebox.showwarning("Warning", "Nothing to save.")
        return

    if not os.path.exists("output"):
        os.makedirs("output")

    filename = datetime.now().strftime("output/DNS_%Y%m%d_%H%M%S.txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)

    messagebox.showinfo("Saved", f"Result saved to\n{filename}")

# ----------------------------
# Buttons
# ----------------------------
button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Lookup",
    width=12,
    command=lookup
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_result
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Copy",
    width=12,
    command=copy_result
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Save",
    width=12,
    command=save_result
).grid(row=0, column=3, padx=5)
# ----------------------------
# Start Application
# ----------------------------
domain_entry.focus()

root.mainloop()