import tkinter as tk
from tkinter import ttk, messagebox
import random


# ================= Password Generator =================
# Character sets for password generation
PassChar_list = [
    list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),   # Uppercase letters
    list("abcdefghijklmnopqrstuvwxyz"),   # Lowercase letters
    list("!@#$%^&*"),                    # Special characters
    list("0123456789")                   # Numbers
]

def PassGen(length, use_upper, use_lower, use_special, use_numbers):
    """Generate a random password based on selected options"""
    active_lists = []
    if use_upper: active_lists.append(PassChar_list[0])
    if use_lower: active_lists.append(PassChar_list[1])
    if use_special: active_lists.append(PassChar_list[2])
    if use_numbers: active_lists.append(PassChar_list[3])

    # Check if at least one type is selected
    if not active_lists:
        messagebox.showwarning("Warning", "Please select at least one character type!")
        return ""

    generated_pass = ""
    selector_list = list(range(len(active_lists)))

    # Generate password with balanced randomness
    for i in range(length):
        selected_index = random.choice(selector_list)
        generated_pass += random.choice(active_lists[selected_index])
        selector_list.remove(selected_index)
        if len(selector_list) < 1:
            selector_list = list(range(len(active_lists)))

    return generated_pass

def generate_password():
    """Handle password generation and show result in the text box"""
    length = 8   # Default password length
    use_upper = check_vars[0].get()
    use_numbers = check_vars[1].get()
    use_special = check_vars[2].get()
    use_lower = check_vars[3].get()

    pwd = PassGen(length, use_upper, use_lower, use_special, use_numbers)
    generated_box.delete("1.0", tk.END)
    generated_box.insert(tk.END, pwd)

# ================= Password Manager Functions =================
def add_record():
    """Add a new password record to the table"""
    username = entry_username.get().strip()
    password = entry_password.get().strip()
    description = text_desc.get("1.0", tk.END).strip()

    if not username or not password:
        messagebox.showwarning("Warning", "Please fill Username and Password!")
        return

    new_id = len(all_items) + 1
    item_id = tree.insert('', tk.END, values=(new_id, username, password, description))
    all_items.append(item_id)

    # Clear input fields
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    text_desc.delete("1.0", tk.END)
    messagebox.showinfo("Success", "Record added successfully ✅")

def edit_record():
    """Edit the selected record"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a record to edit!")
        return

    username = entry_username.get().strip()
    password = entry_password.get().strip()
    description = text_desc.get("1.0", tk.END).strip()

    if not username or not password:
        messagebox.showwarning("Warning", "Username and Password are required!")
        return

    # Update selected row
    tree.item(selected[0], values=(tree.item(selected[0])["values"][0], username, password, description))
    messagebox.showinfo("Edit", "Record updated successfully ✏️")

def delete_record():
    """Delete the selected record"""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a record to delete!")
        return
    tree.delete(selected[0])
    all_items.remove(selected[0])
    messagebox.showinfo("Delete", "Record deleted 🗑️")

def load_sample():
    """Load sample data into the table"""
    global all_items
    all_items.clear()
    for item in tree.get_children():
        tree.delete(item)
    sample_data = [
        (1, "admin", "1234", "Main administrator"),
        (2, "user1", "abcd", "Basic user account"),
        (3, "guest", "xyz", "Temporary account"),
    ]
    for row in sample_data:
        item_id = tree.insert('', tk.END, values=row)
        all_items.append(item_id)

def filter_records(*args):
    """Filter the table in real time based on search input"""
    query = search_var.get().lower().strip()
    for item in all_items:
        values = tree.item(item)["values"]
        text = " ".join(map(str, values)).lower()
        if query in text:
            tree.reattach(item, '', 'end')
        else:
            tree.detach(item)

# ================= GUI Layout =================
root = tk.Tk()
root.title("Password Manager & Generator")
root.geometry("900x650")
root.configure(bg="#f8f9fa")

all_items = []

# ============ Top Frame (split horizontally) ============
top_frame = tk.Frame(root, bg="#f8f9fa")
top_frame.pack(fill="both", expand=True)

# -------- Left: Password Manager --------
left_frame = tk.LabelFrame(top_frame, text="Password Manager", bg="#f8f9fa", padx=8, pady=8)
left_frame.pack(side="left", fill="both", expand=True, padx=8, pady=8)

# Username & Password fields
tk.Label(left_frame, text="Username:", bg="#f8f9fa").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_username = tk.Entry(left_frame, width=20)
entry_username.grid(row=0, column=1, padx=5, pady=5)

tk.Label(left_frame, text="Password:", bg="#f8f9fa").grid(row=0, column=2, padx=5, pady=5, sticky="e")
entry_password = tk.Entry(left_frame, width=20, show="*")
entry_password.grid(row=0, column=3, padx=5, pady=5)

# Description text box
tk.Label(left_frame, text="Description:", bg="#f8f9fa").grid(row=1, column=0, padx=5, pady=5, sticky="ne")
text_desc = tk.Text(left_frame, width=45, height=5, bg="#e6ffff")
text_desc.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky="we")

# Action buttons
btn_frame1 = tk.Frame(left_frame, bg="#f8f9fa")
btn_frame1.grid(row=2, column=0, columnspan=4, pady=10)
tk.Button(btn_frame1, text="➕ Add", bg="#28A745", fg="white", width=10, command=add_record).pack(side="left", padx=5)
tk.Button(btn_frame1, text="✏️ Edit", bg="#FFC107", fg="white", width=10, command=edit_record).pack(side="left", padx=5)
tk.Button(btn_frame1, text="🗑️ Delete", bg="#DC3545", fg="white", width=10, command=delete_record).pack(side="left", padx=5)

# -------- Right: Password Generator --------
right_frame = tk.LabelFrame(top_frame, text="Password Generator", bg="#f8f9fa", padx=8, pady=8)
right_frame.pack(side="right", fill="both", expand=True, padx=8, pady=8)

# Generated password display
tk.Label(right_frame, text="Generated Password:", bg="#f8f9fa").pack(anchor="w")
generated_box = tk.Text(right_frame, height=2, bg="#e6ffff", width=35)
generated_box.pack(fill="x", padx=5, pady=5)

# # Password length selector
# length_frame = tk.Frame(right_frame, bg="#f8f9fa")
# length_frame.pack(anchor="w", padx=5, pady=5)
# tk.Label(length_frame, text="Length:", bg="#f8f9fa").pack(side="left")
# spin_length = tk.Spinbox(length_frame, from_=4, to=32, width=5)
# spin_length.pack(side="left", padx=5)

# Character options checkboxes
options = ["Upper case", "Numbers", "Special char", "Lower Case"]
check_vars = [tk.BooleanVar(value=True) for _ in options]
for i, opt in enumerate(options):
    tk.Checkbutton(right_frame, text=opt, variable=check_vars[i], bg="#f8f9fa").pack(anchor="w", padx=15)

# Generate button
tk.Button(right_frame, text="Generate Password", bg="#17A2B8", fg="white", width=35, command=generate_password).pack(pady=10)

# -------- Search Bar --------
search_frame = tk.Frame(root, bg="#f8f9fa")
search_frame.pack(fill="x", padx=8, pady=5)
tk.Label(search_frame, text="🔍 Search:", bg="#f8f9fa", font=("Tahoma", 11, "bold")).pack(side="left", padx=5)
search_var = tk.StringVar()
entry_search = tk.Entry(search_frame, textvariable=search_var, font=("Consolas", 11), width=100)
entry_search.pack(side="left", padx=10, ipady=5)
search_var.trace_add("write", filter_records)

# -------- Bottom: Table --------
bottom_frame = tk.Frame(root, bg="#f8f9fa")
bottom_frame.pack(fill="both", expand=True, padx=8, pady=8)

columns = ("ID", "Username", "Password", "Description")
tree = ttk.Treeview(bottom_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=160)
tree.column("Description", width=300)
tree.pack(fill="both", expand=True)

# Load initial sample data
load_sample()

# Start main loop
root.mainloop()
