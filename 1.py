import tkinter as tk

# ---------------------------------------------------
# Үндсэн цонх
# ---------------------------------------------------
root = tk.Tk()
root.title("Гоё Калькулятор")
root.resizable(False, False)
root.configure(bg="#2E2E2E")  # Цонхны арын өнгө

# ---------------------------------------------------
# Дэлгэц (Entry)
# ---------------------------------------------------
entry = tk.Entry(
    root,
    font=("Digital-7", 30, "bold"),
    width=14,
    borderwidth=5,
    justify="right",
    bg="#1C1C1C",           # Хар дэлгэц
    fg="#39FF14",            # Ногоон text
    insertbackground="#39FF14"  # Курсорын өнгө
)
entry.grid(row=0, column=0, columnspan=4, pady=10, padx=10)

# Flag: шинэ тоо эхлэх эсэхийг тэмдэглэх
new_number = False

# ---------------------------------------------------
# Товч дарах функц
# ---------------------------------------------------
def tovch_darsan(value):
    """
    Товч дарахад entry дээр тэмдэгт нэмэх.
    Шинэ тоо эхлэх бол өмнөх утгыг устгана.
    """
    global new_number
    if new_number or entry.get() in ["0", "Алдаа"]:
        entry.delete(0, tk.END)
        new_number = False
    entry.insert(tk.END, value)


# ---------------------------------------------------
# Үр дүн бодох функц
# ---------------------------------------------------
def bodoh():
    """
    Entry-д бичигдсэн бодлогыг бодож, үр дүнг дэлгэцэнд харуулна.
    Алдаа гарвал "Алдаа" гэж харуулна.
    """
    global new_number
    try:
        result = eval(entry.get())  # Арифметик бодлого
        entry.delete(0, tk.END)
        entry.insert(0, result)
        new_number = True  # Дараагийн тоо шинэ утга болно
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Алдаа")
        new_number = True


# ---------------------------------------------------
# Дэлгэцийг цэвэрлэх функц
# ---------------------------------------------------
def tseverleh():
    """
    Дэлгэцийг цэвэрлэнэ.
    """
    global new_number
    entry.delete(0, tk.END)
    new_number = False


# ---------------------------------------------------
# Товчнууд болон өнгө
# ---------------------------------------------------
buttons = [
    ("7", "#555"), ("8", "#555"), ("9", "#555"), ("+", "#FF9500"),
    ("4", "#555"), ("5", "#555"), ("6", "#555"), ("-", "#FF9500"),
    ("1", "#555"), ("2", "#555"), ("3", "#555"), ("*", "#FF9500"),
    ("0", "#555"), (".", "#555"), ("=", "#34C759"), ("/", "#FF9500")
]

row = 1
col = 0

for (text, color) in buttons:
    # "=" товч бол bodoh() функц ажиллана, бусад тохиолдолд entry-д тэмдэгт нэмнэ
    action = bodoh if text == "=" else lambda x=text: tovch_darsan(x)

    btn = tk.Button(
        root,
        text=text,
        width=5,
        height=2,
        bg=color,
        fg="white",
        font=("Arial", 18, "bold"),
        command=action
    )
    btn.grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

# ---------------------------------------------------
# Clear товч
# ---------------------------------------------------
btn_clear = tk.Button(
    root,
    text="C",
    width=22,
    height=2,
    bg="#FF3B30",
    fg="white",
    font=("Arial", 18, "bold"),
    command=tseverleh
)
btn_clear.grid(row=row, column=0, columnspan=4, pady=10)

# ---------------------------------------------------
# Программыг ажиллуулах
# ---------------------------------------------------
root.mainloop()

