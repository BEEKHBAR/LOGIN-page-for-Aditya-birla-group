import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------- GRADE FUNCTION ---------------------- #
def get_grade(marks, outof):
    percent = (marks / outof) * 100
    if percent >= 91:
        return "A1"
    elif percent >= 81:
        return "A2"
    elif percent >= 71:
        return "B1"
    elif percent >= 61:
        return "B2"
    elif percent >= 51:
        return "C1"
    elif percent >= 41:
        return "C2"
    elif percent >= 33:
        return "D"
    else:
        return "E"

# ---------------------- GENERATE REPORT ---------------------- #
def generate_report():
    try:
        data = {}
        for sub in subjects:
            ia1 = float(entries[sub]["IA1"].get())
            u1 = float(entries[sub]["U1"].get())
            t1 = float(entries[sub]["T1"].get())
            ia2 = float(entries[sub]["IA2"].get())
            u2 = float(entries[sub]["U2"].get())
            t2 = float(entries[sub]["T2"].get())
            outof = float(entries[sub]["OUTOF"].get())

            total = ia1 + u1 + t1 + ia2 + u2 + t2
            grade = get_grade(total, outof)

            data[sub] = [ia1, u1, t1, ia2, u2, t2, total, grade]

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers in marks section!")
        return

    # ---------------- REPORT WINDOW ---------------- #
    report = tk.Toplevel(root)
    report.title("Final Report Card")
    report.geometry("1200x800")
    report.configure(bg="#f0f8ff")  # Light blue background

    # Add scrollbars to report window
    canvas = tk.Canvas(report, bg="#f0f8ff")
    v_scrollbar = tk.Scrollbar(report, orient="vertical", command=canvas.yview)
    h_scrollbar = tk.Scrollbar(report, orient="horizontal", command=canvas.xview)
    canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    v_scrollbar.pack(side="right", fill="y")
    h_scrollbar.pack(side="bottom", fill="x")

    report_frame = tk.Frame(canvas, bg="#f0f8ff")
    canvas.create_window((0, 0), window=report_frame, anchor="nw")

    def on_report_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    report_frame.bind("<Configure>", on_report_frame_configure)

    # Header
    header_frame = tk.Frame(report_frame, bg="#4682b4", pady=10)
    header_frame.pack(fill="x")
    tk.Label(header_frame, text="NIRMALA CONVENT HIGH SCHOOL", font=("Arial", 24, "bold"), bg="#4682b4", fg="white").pack()
    tk.Label(header_frame, text="Renukoot, Sonbhadra, Uttar Pradesh", font=("Arial", 14), bg="#4682b4", fg="white").pack()

    # Student Info
    info_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    info_frame.pack(fill="x")
    tk.Label(
        info_frame,
        text=f"STUDENT: {name_entry.get()}     CLASS: {class_entry.get()}     ROLL: {roll_entry.get()}",
        font=("Arial", 14, "bold"), bg="#f0f8ff"
    ).pack()

    # Marks Table
    table_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=20)
    table_frame.pack()

    style = ttk.Style()
    style.configure("Treeview", font=("Arial", 12), rowheight=25)
    style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#4682b4", foreground="white")
    style.map("Treeview", background=[("selected", "#87ceeb")])

    tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100, anchor="center")

    for sub in subjects:
        tree.insert("", tk.END, values=[entries[sub]["NAME"].get()] + data[sub])

    tree.pack()

    # Total
    total_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    total_frame.pack(fill="x")
    grand_total = sum(data[sub][6] for sub in subjects)
    tk.Label(total_frame, text=f"GRAND TOTAL: {grand_total}", font=("Arial", 16, "bold"), bg="#f0f8ff").pack()

    # Co-Scholastic Area
    co_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    co_frame.pack(fill="x")
    tk.Label(co_frame, text="CO-SCHOLASTIC AREAS (A–E Grade)", font=("Arial", 16, "bold"), bg="#f0f8ff").pack()
    ttk.Separator(co_frame, orient='horizontal').pack(fill='x', pady=5)

    for c in co_scholastic_entries:
        tk.Label(co_frame, text=f"{c}: {co_scholastic_entries[c].get()}", font=("Arial", 12), bg="#f0f8ff").pack(anchor="w", padx=20)

    # Attendance
    att_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    att_frame.pack(fill="x")
    tk.Label(att_frame, text="ATTENDANCE", font=("Arial", 16, "bold"), bg="#f0f8ff").pack()
    tk.Label(att_frame, text=f"Term 1: {att1_entry.get()} days     Term 2: {att2_entry.get()} days",
             font=("Arial", 12), bg="#f0f8ff").pack()

    # Remarks
    remark_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    remark_frame.pack(fill="x")
    tk.Label(remark_frame, text="CLASS TEACHER'S REMARK:", font=("Arial", 16, "bold"), bg="#f0f8ff").pack()
    tk.Label(remark_frame, text=remark_entry.get(), font=("Arial", 12), bg="#f0f8ff").pack()

    # Signatures
    sign_frame = tk.Frame(report_frame, bg="#f0f8ff", pady=10)
    sign_frame.pack(fill="x")
    tk.Label(sign_frame, text="Signatures:", font=("Arial", 16, "bold"), bg="#f0f8ff").pack()
    tk.Label(sign_frame, text=f"Class Teacher: {teacher_entry.get()}", font=("Arial", 12), bg="#f0f8ff").pack(anchor="w", padx=20)
    tk.Label(sign_frame, text=f"Principal: {principal_entry.get()}", font=("Arial", 12), bg="#f0f8ff").pack(anchor="w", padx=20)

# ---------------------- CREATE SUBJECT FIELDS ---------------------- #
def create_subject_fields():
    global subjects, entries

    try:
        n = int(num_subjects_entry.get())
        if n <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number of subjects!")
        return

    subjects = []
    entries = {}

    for widget in marks_frame.winfo_children():
        widget.destroy()

    tk.Label(marks_frame, text="Subject Name", font=("Arial", 12, "bold"), bg="#f0f8ff").grid(row=0, column=0, padx=5, pady=5)
    headers = ["IA1", "U1", "T1", "IA2", "U2", "T2", "Out Of"]
    for i, h in enumerate(headers, start=1):
        tk.Label(marks_frame, text=h, font=("Arial", 12, "bold"), bg="#f0f8ff").grid(row=0, column=i, padx=5, pady=5)

    for r in range(1, n + 1):
        sub_entry = tk.Entry(marks_frame, width=15, font=("Arial", 10))
        sub_entry.grid(row=r, column=0, padx=5, pady=5)
        sub_name = f"SUB{r}"
        subjects.append(sub_name)

        entries[sub_name] = {"NAME": sub_entry}

        for c, h in enumerate(headers, start=1):
            box = tk.Entry(marks_frame, width=10, font=("Arial", 10))
            box.grid(row=r, column=c, padx=5, pady=5)
            entries[sub_name][h.replace(" ", "").upper()] = box

# ---------------------- MAIN WINDOW ---------------------- #
root = tk.Tk()
root.title("Report Card Generator")
root.geometry("1400x900")
root.configure(bg="#f0f8ff")  # Light blue background

# Add scrollbars to main window
canvas = tk.Canvas(root, bg="#f0f8ff")
v_scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
h_scrollbar = tk.Scrollbar(root, orient="horizontal", command=canvas.xview)
canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
v_scrollbar.pack(side="right", fill="y")
h_scrollbar.pack(side="bottom", fill="x")

main_frame = tk.Frame(canvas, bg="#f0f8ff")
canvas.create_window((0, 0), window=main_frame, anchor="nw")

def on_main_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

main_frame.bind("<Configure>", on_main_frame_configure)

# Title
title_frame = tk.Frame(main_frame, bg="#4682b4", pady=15)
title_frame.pack(fill="x")
tk.Label(title_frame, text="REPORT CARD SOFTWARE", font=("Arial", 28, "bold"), bg="#4682b4", fg="white").pack()

# Student Info
info_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=10)
info_frame.pack(fill="x")
tk.Label(info_frame, text="Student Name:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, padx=10)
name_entry = tk.Entry(info_frame, width=25, font=("Arial", 10))
name_entry.grid(row=0, column=1, padx=10)

tk.Label(info_frame, text="Class:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=2, padx=10)
class_entry = tk.Entry(info_frame, width=10, font=("Arial", 10))
class_entry.grid(row=0, column=3, padx=10)

tk.Label(info_frame, text="Roll No:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=4, padx=10)
roll_entry = tk.Entry(info_frame, width=10, font=("Arial", 10))
roll_entry.grid(row=0, column=5, padx=10)

# No. of subjects
num_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=10)
num_frame.pack(fill="x")
tk.Label(num_frame, text="Number of Subjects: ", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, padx=10)
num_subjects_entry = tk.Entry(num_frame, width=5, font=("Arial", 10))
num_subjects_entry.grid(row=0, column=1, padx=10)

tk.Button(num_frame, text="Create Subject Fields", font=("Arial", 12, "bold"), bg="#32cd32", fg="white", command=create_subject_fields).grid(row=0, column=2, padx=20)

marks_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=20)
marks_frame.pack(fill="x")

columns = ["Subject", "IA1", "Unit1", "Term1", "IA2", "Unit2", "Term2", "Total", "Grade"]

# Co-Scholastic Area Inputs
co_title_frame = tk.Frame(main_frame, bg="#4682b4", pady=10)
co_title_frame.pack(fill="x")
tk.Label(co_title_frame, text="CO-SCHOLASTIC AREAS", font=("Arial", 18, "bold"), bg="#4682b4", fg="white").pack()

co_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=10)
co_frame.pack(fill="x")

co_scholastic_entries = {}
areas = ["Drawing", "Moral Science", "Work Education", "Games", "Health & Physical Education"]

for i, area in enumerate(areas):
    tk.Label(co_frame, text=area + ":", font=("Arial", 12), bg="#f0f8ff").grid(row=i, column=0, padx=10, pady=5, sticky="w")
    ent = tk.Entry(co_frame, width=5, font=("Arial", 10))
    ent.grid(row=i, column=1, padx=10, pady=5)
    co_scholastic_entries[area] = ent

# Attendance
att_title_frame = tk.Frame(main_frame, bg="#4682b4", pady=10)
att_title_frame.pack(fill="x")
tk.Label(att_title_frame, text="ATTENDANCE", font=("Arial", 18, "bold"), bg="#4682b4", fg="white").pack()

att_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=10)
att_frame.pack(fill="x")

tk.Label(att_frame, text="Term 1 Days: ", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, padx=10)
att1_entry = tk.Entry(att_frame, width=8, font=("Arial", 10))
att1_entry.grid(row=0, column=1, padx=10)

tk.Label(att_frame, text="Term 2 Days: ", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=2, padx=10)
att2_entry = tk.Entry(att_frame, width=8, font=("Arial", 10))
att2_entry.grid(row=0, column=3, padx=10)

# Remarks & Signatures
sign_title_frame = tk.Frame(main_frame, bg="#4682b4", pady=10)
sign_title_frame.pack(fill="x")
tk.Label(sign_title_frame, text="REMARKS & SIGNATURES", font=("Arial", 18, "bold"), bg="#4682b4", fg="white").pack()

sign_frame = tk.Frame(main_frame, bg="#f0f8ff", pady=10)
sign_frame.pack(fill="x")

tk.Label(sign_frame, text="Class Teacher Remark:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, padx=10, pady=5, sticky="w")
remark_entry = tk.Entry(sign_frame, width=40, font=("Arial", 10))
remark_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(sign_frame, text="Teacher Name:", font=("Arial", 12), bg="#f0f8ff").grid(row=1, column=0, padx=10, pady=5, sticky="w")
teacher_entry = tk.Entry(sign_frame, width=20, font=("Arial", 10))
teacher_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(sign_frame, text="Principal Name:", font=("Arial", 12), bg="#f0f8ff").grid(row=2, column=0, padx=10, pady=5, sticky="w")
principal_entry = tk.Entry(sign_frame, width=20, font=("Arial", 10))
principal_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Button(main_frame, text="Generate Report Card", font=("Arial", 16, "bold"),
          bg="#ff4500", fg="white", command=generate_report).pack(pady=20)

root.mainloop()

