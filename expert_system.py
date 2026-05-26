import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# ------------------------------------------------
# 1. DISEASE DATABASE WITH REMEDIES + DOCTOR RECOMMENDATION
# ------------------------------------------------
diseases = {
    "Dengue": {
        "symptoms": ["high_fever", "severe_headache", "joint_pain", "nausea", "rash"],
        "remedy": "Drink ORS, avoid ibuprofen, take paracetamol, rest well, consult a doctor.",
        "doctor": "General Physician / Infectious Disease Specialist"
    },
    "Common Cold": {
        "symptoms": ["runny_nose", "sore_throat", "mild_fever", "sneezing", "cough"],
        "remedy": "Steam inhalation, warm fluids, vitamin C, rest.",
        "doctor": "General Physician"
    },
    "Flu": {
        "symptoms": ["fever", "fatigue", "dry_cough", "chills", "body_ache"],
        "remedy": "Rest, hydration, paracetamol for fever, avoid cold foods.",
        "doctor": "General Physician"
    },
    "Typhoid": {
        "symptoms": ["high_fever", "abdominal_pain", "headache", "fatigue", "loss_of_appetite"],
        "remedy": "Drink clean water, eat soft foods, take antibiotics with doctor advice.",
        "doctor": "Gastroenterologist"
    },
    "COVID-19": {
        "symptoms": ["fever", "dry_cough", "fatigue", "loss_of_smell", "breathing_difficulty"],
        "remedy": "Self-isolate, steam inhalation, warm water, doctor consultation if severe.",
        "doctor": "Pulmonologist"
    },
    "Malaria": {
        "symptoms": ["high_fever", "chills", "sweating", "nausea", "headache"],
        "remedy": "Take antimalarial drugs, sleep under mosquito net, rest properly.",
        "doctor": "Infectious Disease Specialist"
    }
}

# Collect unique symptoms
all_symptoms = sorted({sym for d in diseases.values() for sym in d["symptoms"]})


# ------------------------------------------------
# 2. SEVERITY CALCULATION
# ------------------------------------------------
def get_severity(matched, total):
    ratio = matched / total

    if ratio >= 0.75:
        return "HIGH", "red"
    elif ratio >= 0.50:
        return "MEDIUM", "orange"
    else:
        return "LOW", "green"


# ------------------------------------------------
# 3. DIAGNOSIS LOGIC
# ------------------------------------------------
def diagnose():
    name = entry_name.get().strip()
    age = entry_age.get().strip()

    text_result.config(state=tk.NORMAL)
    text_result.delete("1.0", tk.END)

    if not name or not age:
        text_result.insert(tk.END, "⚠ Please enter patient name and age.\n")
        text_result.config(state=tk.DISABLED)
        return

    selected = [s for s, v in symptom_vars.items() if v.get() == 1]

    if not selected:
        text_result.insert(tk.END, "⚠ Please select at least one symptom.\n")
        text_result.config(state=tk.DISABLED)
        return

    matched_results = {}

    for disease, info in diseases.items():
        matched = len(set(selected) & set(info["symptoms"]))
        if matched > 0:
            matched_results[disease] = matched

    if not matched_results:
        text_result.insert(tk.END, "❌ No disease matched your symptoms.\n")
        text_result.config(state=tk.DISABLED)
        return

    # Patient Info
    text_result.insert(tk.END, f"👤 Patient Name: {name}\n", "bold")
    text_result.insert(tk.END, f"🎂 Age: {age}\n\n", "bold")

    text_result.insert(tk.END, "🔍 Possible Diseases\n\n", "title")

    for disease, matched in sorted(matched_results.items(), key=lambda x: -x[1]):
        total_symptoms = len(diseases[disease]["symptoms"])
        probability = (matched / total_symptoms) * 100

        severity, color = get_severity(matched, total_symptoms)
        remedy = diseases[disease]["remedy"]
        doctor = diseases[disease]["doctor"]

        text_result.insert(tk.END, f"● {disease}\n", "disease")
        text_result.insert(tk.END, f"   ➤ Symptoms Match: {matched}/{total_symptoms}\n")
        text_result.insert(tk.END, f"   ➤ Probability: {probability:.1f}%\n", "prob")
        text_result.insert(tk.END, f"   ➤ Severity: ", "bold")
        text_result.insert(tk.END, f"{severity}\n", color)
        text_result.insert(tk.END, f"   ➤ Remedy: {remedy}\n", "remedy")
        text_result.insert(tk.END, f"   ➤ Recommended Doctor: {doctor}\n\n", "doctor")

    text_result.config(state=tk.DISABLED)


# ------------------------------------------------
# 4. RESET CHECKBOXES & TEXT
# ------------------------------------------------
def reset_all():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)

    for var in symptom_vars.values():
        var.set(0)

    text_result.config(state=tk.NORMAL)
    text_result.delete("1.0", tk.END)
    text_result.config(state=tk.DISABLED)


# ------------------------------------------------
# 5. SAVE RESULT
# ------------------------------------------------
def save_result():
    content = text_result.get("1.0", tk.END).strip()
    if not content:
        messagebox.showwarning("Empty", "No diagnosis result to save.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(content)
        messagebox.showinfo("Saved", "Diagnosis result saved successfully!")


# ------------------------------------------------
# 6. GUI DESIGN
# ------------------------------------------------
root = tk.Tk()
root.title("Medical Diagnosis Expert System")
root.geometry("600x820")
root.configure(bg="#cce7ff")

title = tk.Label(root, text="Medical Diagnosis System",
                 font=("Arial", 20, "bold"), bg="#cce7ff", fg="#003366")
title.pack(pady=10)

# Patient Info
frame_info = tk.Frame(root, bg="#cce7ff")
frame_info.pack(pady=5)

tk.Label(frame_info, text="Patient Name:", bg="#cce7ff", font=("Arial", 12)).grid(row=0, column=0)
entry_name = tk.Entry(frame_info, width=25)
entry_name.grid(row=0, column=1, padx=10)

tk.Label(frame_info, text="Age:", bg="#cce7ff", font=("Arial", 12)).grid(row=1, column=0)
entry_age = tk.Entry(frame_info, width=25)
entry_age.grid(row=1, column=1, padx=10)

# Symptoms Checklist
frame_container = tk.Frame(root, bg="#cce7ff")
canvas = tk.Canvas(frame_container, height=300, bg="#e6f3ff")
scroll_sym = tk.Scrollbar(frame_container, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas, bg="#e6f3ff")
scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scroll_sym.set)

frame_container.pack(pady=10)
canvas.pack(side="left", fill="both", expand=True)
scroll_sym.pack(side="right", fill="y")

symptom_vars = {}
for s in all_symptoms:
    var = tk.IntVar()
    chk = tk.Checkbutton(scrollable_frame, text=s.replace("_", " ").title(),
                         variable=var, bg="#e6f3ff")
    chk.pack(anchor="w")
    symptom_vars[s] = var

# Buttons
btn_frame = tk.Frame(root, bg="#cce7ff")
btn_frame.pack(pady=15)

style = ttk.Style()
style.configure("TButton", font=("Arial", 11), padding=6)

ttk.Button(btn_frame, text="Diagnose", command=diagnose).grid(row=0, column=0, padx=10)
ttk.Button(btn_frame, text="Reset", command=reset_all).grid(row=0, column=1, padx=10)
ttk.Button(btn_frame, text="Save Result", command=save_result).grid(row=0, column=2, padx=10)

# Result Display
result_frame = tk.Frame(root)
result_frame.pack(fill="both", expand=True)

scroll_result = tk.Scrollbar(result_frame)
scroll_result.pack(side="right", fill="y")

text_result = tk.Text(result_frame, wrap=tk.WORD, height=12,
                      yscrollcommand=scroll_result.set, font=("Arial", 12))
text_result.pack(fill="both", expand=True)
scroll_result.config(command=text_result.yview)

# Styling tags
text_result.tag_config("title", font=("Arial", 16, "bold"), foreground="#003366")
text_result.tag_config("disease", font=("Arial", 14, "bold"), foreground="#004080")
text_result.tag_config("prob", foreground="#0066cc", font=("Arial", 12, "bold"))
text_result.tag_config("remedy", foreground="green", font=("Arial", 11, "italic"))
text_result.tag_config("doctor", foreground="purple", font=("Arial", 11, "italic"))
text_result.tag_config("bold", font=("Arial", 12, "bold"))
text_result.tag_config("red", foreground="red")
text_result.tag_config("orange", foreground="darkorange")
text_result.tag_config("green", foreground="green")

text_result.config(state=tk.DISABLED)

root.mainloop()
