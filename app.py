import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import datetime
import calendar
import os

file = "kharcha.xlsx"
categories = ["Food", "Groceries", "Shopping", "Travel", "Recharge",
              "Household Essentials", "Study", "Health", "Other", "No Expense"]
emoji = {"Food": "🍔", "Groceries": "🛒", "Shopping": "🛍️", "Travel": "🚌",
         "Recharge": "📱", "Household Essentials": "🏠", "Study": "📚",
         "Health": "💊", "Other": "✨", "No Expense": "😎"}
today = datetime.date.today()
displayed_indices = []

BG = "#F3EFFF"
CARD = "white"
PURPLE = "#7C3AED"
FONT = "Segoe UI"

def load_df():
    if os.path.exists(file):
        return pd.read_excel(file)
    return pd.DataFrame(columns=["Date", "Amount", "Category", "Note"])

def summary_data():
    df = load_df()
    total = 0
    if not df.empty:
        df["Date"] = pd.to_datetime(df["Date"])
        df = df[(df["Date"].dt.year == today.year) &
                (df["Date"].dt.month == today.month)]
        total = int(df[df["Category"] != "No Expense"]["Amount"].sum())

    if not os.path.exists("budget.txt") or not os.path.exists("saving.txt"):
        return total, "-", "-", "-"

    with open("budget.txt") as f:
        budget = int(f.read())
    with open("saving.txt") as f:
        saving = int(f.read())
    limit = budget - saving
    days_left = calendar.monthrange(today.year, today.month)[1] - today.day + 1
    roz = round((limit - total) / days_left) if total < limit else 0
    return total, limit, limit - total, roz

def refresh():
    total, limit, bache, roz = summary_data()
    total_label.config(text=f"Rs {total}")
    limit_label.config(text=f"Rs {limit}")
    bache_label.config(text=f"Rs {bache}")
    roz_label.config(text=f"Rs {roz}")

    df = load_df()
    listbox.delete(0, tk.END)
    displayed_indices.clear()
    for i, (idx, row) in enumerate(df.tail(10).iloc[::-1].iterrows()):
        displayed_indices.append(idx)
        date = pd.to_datetime(row["Date"]).date()
        note = "" if pd.isna(row["Note"]) else row["Note"]
        icon = emoji.get(row["Category"], "✨")
        listbox.insert(tk.END,
                       f"  {icon}  {date}    {row['Category']}    Rs {row['Amount']}    {note}")
        listbox.itemconfig(i, bg="#F3EFFF" if i % 2 else "white")

def add_expense():
    category = category_box.get()
    note = note_entry.get().strip()

    try:
        date = datetime.datetime.strptime(date_entry.get().strip(), "%Y-%m-%d").date()
    except ValueError:
        messagebox.showerror("Galti 😅", "Date aise likho: 2026-12-26")
        return

    if category == "No Expense":
        amount = 0
    else:
        jawab = amount_entry.get().strip()
        if not jawab.isdigit() or int(jawab) <= 0:
            messagebox.showerror("Galti 😅", "Sahi amount likho, jaise 150")
            return
        amount = int(jawab)

    df = load_df()
    new_row = pd.DataFrame([{"Date": date, "Amount": amount,
                             "Category": category, "Note": note}])
    df = pd.concat([df, new_row], ignore_index=True)
    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df = df.sort_values("Date").reset_index(drop=True)
    df.to_excel(file, index=False)

    amount_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)
    refresh()
    messagebox.showinfo("Ho gaya 🎉", f"{emoji[category]} {category} Rs {amount} add ho gaya")

def delete_expense():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Galti 😅", "Pehle list se ek entry select karo")
        return
    if not messagebox.askyesno("Pakka? 🗑️", "Ye entry delete kar dun?"):
        return
    df = load_df()
    df = df.drop(displayed_indices[selected[0]]).reset_index(drop=True)
    df.to_excel(file, index=False)
    refresh()
    messagebox.showinfo("Ho gaya 🗑️", "Entry delete ho gayi")

def set_budget():
    jawab_b = budget_entry.get().strip()
    jawab_s = saving_entry.get().strip()
    if not jawab_b.isdigit() or not jawab_s.isdigit():
        messagebox.showerror("Galti 😅", "Budget aur saving me number likho")
        return
    with open("budget.txt", "w") as f:
        f.write(jawab_b)
    with open("saving.txt", "w") as f:
        f.write(jawab_s)
    with open("budget_mahina.txt", "w") as f:
        f.write(today.strftime("%Y-%m"))
    refresh()
    messagebox.showinfo("Ho gaya 🎯", "Budget set ho gaya")

def show_graph():
    import matplotlib.pyplot as plt
    df = load_df()
    df["Date"] = pd.to_datetime(df["Date"])
    df = df[(df["Date"].dt.year == today.year) &
            (df["Date"].dt.month == today.month)]
    category_wise = df[df["Category"] != "No Expense"].groupby("Category")["Amount"].sum()
    if category_wise.empty:
        messagebox.showinfo("Graph 📊", "Is mahine abhi kharcha nahi hai")
        return
    plt.figure(figsize=(9, 5))
    colors = ["#7C3AED", "#F59E0B", "#10B981", "#3B82F6",
              "#EC4899", "#EF4444", "#14B8A6", "#F97316", "#6366F1"]
    category_wise.plot(kind="bar", color=colors[:len(category_wise)])
    for i, value in enumerate(category_wise):
        plt.text(i, value + 20, str(value), ha="center", fontweight="bold")
    plt.title(today.strftime("%B %Y") + " Kharcha by Category 💸")
    plt.ylabel("Amount (Rs)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("bar_chart.png", dpi=150)
    plt.show()

def card(parent):
    frame = tk.Frame(parent, bg=CARD, padx=20, pady=15,
                     highlightbackground="#DDD6FE", highlightthickness=2)
    frame.pack(fill="x", padx=25, pady=8)
    return frame

def label(parent, text, size=11, bold=False, bg=CARD, color="#1F2937"):
    return tk.Label(parent, text=text, bg=bg, fg=color,
                    font=(FONT, size, "bold" if bold else "normal"))

def button(parent, text, command, color):
    return tk.Button(parent, text=text, command=command, bg=color, fg="white",
                     font=(FONT, 12, "bold"), relief="flat", cursor="hand2",
                     activebackground=color, activeforeground="white", pady=8)

def entry(parent, width=22):
    return tk.Entry(parent, width=width, font=(FONT, 12),
                    relief="solid", bd=1, bg="#FAFAFF")

window = tk.Tk()
window.title("💸 Mera Kharcha Tracker")
window.geometry("760x860")
window.configure(bg=BG)

# ===== SCROLLBAR START =====
canvas = tk.Canvas(window, bg=BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(window, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

main = tk.Frame(canvas, bg=BG)
main_id = canvas.create_window((0, 0), window=main, anchor="nw")

main.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.bind("<Configure>", lambda e: canvas.itemconfig(main_id, width=e.width))

def on_mousewheel(event):
    if event.widget.winfo_class() == "Listbox":
        return
    canvas.yview_scroll(int(-event.delta / 120), "units")

window.bind_all("<MouseWheel>", on_mousewheel)
# ===== SCROLLBAR END =====

tk.Label(main, text="💸 Mera Kharcha Tracker 🧾", bg=BG, fg=PURPLE,
         font=(FONT, 24, "bold")).pack(pady=(18, 2))
tk.Label(main, text=f"📅 {today.strftime('%B %Y')}  •  paisa sambhal ke, bhai 😎",
         bg=BG, fg="#6B7280", font=(FONT, 11)).pack(pady=(0, 8))

stats = tk.Frame(main, bg=BG)
stats.pack(fill="x", padx=25, pady=5)
boxes = [("💰 Total Kharcha", "#FEE2E2", "#DC2626"),
         ("🎯 Limit", "#DBEAFE", "#2563EB"),
         ("🟢 Bache Hue", "#D1FAE5", "#059669"),
         ("📆 Roz Ka", "#FEF3C7", "#D97706")]
value_labels = []
for title, bg_color, fg_color in boxes:
    box = tk.Frame(stats, bg=bg_color, padx=10, pady=12)
    box.pack(side="left", expand=True, fill="x", padx=5)
    tk.Label(box, text=title, bg=bg_color, fg="#374151",
             font=(FONT, 10, "bold")).pack()
    value = tk.Label(box, text="Rs 0", bg=bg_color, fg=fg_color,
                     font=(FONT, 17, "bold"))
    value.pack()
    value_labels.append(value)
total_label, limit_label, bache_label, roz_label = value_labels

add_card = card(main)
label(add_card, "➕ Naya Kharcha Likho", 14, True).pack(anchor="w", pady=(0, 10))

form = tk.Frame(add_card, bg=CARD)
form.pack()
rows = [("📅 Date:", "date"), ("🏷️ Category:", "category"),
        ("💵 Amount:", "amount"), ("📝 Note:", "note")]
widgets = {}
for i, (text, key) in enumerate(rows):
    label(form, text, 12, True).grid(row=i, column=0, sticky="e", padx=10, pady=6)
    if key == "category":
        widget = ttk.Combobox(form, values=categories, width=20,
                              state="readonly", font=(FONT, 12))
        widget.current(0)
    else:
        widget = entry(form)
    widget.grid(row=i, column=1, pady=6)
    widgets[key] = widget

date_entry = widgets["date"]
date_entry.insert(0, str(today))
category_box = widgets["category"]
amount_entry = widgets["amount"]
note_entry = widgets["note"]

btn_row = tk.Frame(add_card, bg=CARD)
btn_row.pack(fill="x", pady=(12, 0))
button(btn_row, "➕ Kharcha Add Karo", add_expense, PURPLE).pack(
    side="left", expand=True, fill="x", padx=(0, 6))
button(btn_row, "📊 Graph Dekho", show_graph, "#F59E0B").pack(
    side="left", expand=True, fill="x", padx=(6, 0))

budget_card = card(main)
label(budget_card, "🎯 Budget Set Karo  (mahine me ek baar)", 14, True).pack(
    anchor="w", pady=(0, 10))

budget_row = tk.Frame(budget_card, bg=CARD)
budget_row.pack(fill="x")
label(budget_row, "💼 Budget:", 12, True).pack(side="left")
budget_entry = entry(budget_row, 12)
budget_entry.pack(side="left", padx=(5, 15))
label(budget_row, "🐷 Saving:", 12, True).pack(side="left")
saving_entry = entry(budget_row, 12)
saving_entry.pack(side="left", padx=(5, 15))
button(budget_row, "✅ Set Karo", set_budget, "#10B981").pack(
    side="left", expand=True, fill="x")

list_card = card(main)
label(list_card, "🧾 Aakhri 10 Entry", 14, True).pack(anchor="w", pady=(0, 8))
listbox = tk.Listbox(list_card, width=72, height=10, font=(FONT, 11),
                     relief="flat", highlightthickness=0, activestyle="none")
listbox.pack(fill="x")
button(list_card, "🗑️ Select Ki Hui Entry Delete Karo", delete_expense, "#EF4444").pack(
    fill="x", pady=(8, 0))

refresh()
window.mainloop()
