import tkinter as tk

# -------------------------
# Patrón Observer correcto
# -------------------------

class Subject:
    """El semáforo (Sujeto) mantiene una lista de autos (Observadores)."""
    def __init__(self):
        self._observers = []
        self._state = "Verde"

    def attach(self, observer):
        self._observers.append(observer)

    def set_state(self, state):
        self._state = state
        self.notify()

    def notify(self):
        for obs in self._observers:
            obs.update(self._state)

class AutoLabel:
    """Cada auto es un observador que reacciona al semáforo."""
    def __init__(self, parent, name):
        self.label = tk.Label(parent, text=f"{name}: Avanzando ✅", font=("Arial", 14))
        self.label.pack(pady=5)

    def update(self, state):
        if state == "Rojo":
            self.label.config(text="🚗 Frenando...")
        elif state == "Amarillo":
            self.label.config(text="🚗 Precaución ⚠️")
        else:
            self.label.config(text="🚗 Avanzando ✅")

def main():
    root = tk.Tk()
    root.title("Patrón Observer - Semáforo y Autos")
    root.geometry("400x300")  # Ventana más grande

    subject = Subject()

    # Crear tres autos observadores
    auto1 = AutoLabel(root, "Auto 1")
    auto2 = AutoLabel(root, "Auto 2")
    auto3 = AutoLabel(root, "Auto 3")

    subject.attach(auto1)
    subject.attach(auto2)
    subject.attach(auto3)

    # Botones de colores reales
    tk.Button(root, text="Rojo", bg="red", fg="white", command=lambda: subject.set_state("Rojo")).pack(pady=5)
    tk.Button(root, text="Amarillo", bg="yellow", command=lambda: subject.set_state("Amarillo")).pack(pady=5)
    tk.Button(root, text="Verde", bg="green", fg="white", command=lambda: subject.set_state("Verde")).pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
