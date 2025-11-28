import tkinter as tk
import subprocess

# -------------------------
# Ventana principal
# -------------------------
# Permite ejecutar cada escenario desde un botón.

def run_patron():
    subprocess.run(["python", "patron.py"])

def run_antipatron():
    subprocess.run(["python", "antipatron.py"])

def run_no_uso():
    subprocess.run(["python", "no_uso_patron.py"])

root = tk.Tk()
root.title("Demo Observer - Semáforo y Autos")
root.geometry("300x200")

tk.Label(root, text="Escenarios del patrón Observer", font=("Arial", 14)).pack(pady=10)

tk.Button(root, text="Patrón Observer (Correcto)", command=run_patron).pack(pady=5)
tk.Button(root, text="Antipatrón (Mal uso)", command=run_antipatron).pack(pady=5)
tk.Button(root, text="No uso del patrón", command=run_no_uso).pack(pady=5)

root.mainloop()
