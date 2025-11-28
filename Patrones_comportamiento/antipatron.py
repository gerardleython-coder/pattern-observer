import tkinter as tk

# -------------------------
# Antipatrón Observer
# -------------------------
# En este ejemplo, los autos reaccionan MAL al semáforo:
# - Auto 1 acelera en rojo (cuando debería frenar).
# - Auto 2 ignora el amarillo (cuando debería tener precaución).
# - Auto 3 frena en verde (cuando debería avanzar).
# Esto muestra un mal diseño del patrón Observer.

class Subject:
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

class AutoProblematico:
    """Cada auto reacciona de forma incorrecta al semáforo."""
    def __init__(self, parent, name, tipo):
        self.tipo = tipo  # define qué error comete
        self.label = tk.Label(parent, text=f"{name}: Avanzando ✅", font=("Arial", 14))
        self.label.pack(pady=5)

    def update(self, state):
        if self.tipo == "acelera_en_rojo":
            if state == "Rojo":
                self.label.config(text="🚗 ¡Acelerando en Rojo! ❌", fg="red")
            else:
                self.label.config(text=f"🚗 Estado {state} (sin error)")
        elif self.tipo == "ignora_amarillo":
            if state == "Amarillo":
                self.label.config(text="🚗 Ignorando precaución ❌", fg="red")
            else:
                self.label.config(text=f"🚗 Estado {state} (sin error)")
        elif self.tipo == "frena_en_verde":
            if state == "Verde":
                self.label.config(text="🚗 Frenando en Verde ❌", fg="red")
            else:
                self.label.config(text=f"🚗 Estado {state} (sin error)")

def main():
    root = tk.Tk()
    root.title("Antipatrón Observer - Semáforo y Autos")
    root.geometry("500x400")

    # Mensaje explicativo arriba
    tk.Label(root, text="⚠️ Antipatrón: los autos reaccionan mal al semáforo", 
             font=("Arial", 14), fg="red").pack(pady=10)

    subject = Subject()

    # Crear tres autos problemáticos con distintos errores
    auto1 = AutoProblematico(root, "Auto 1", "acelera_en_rojo")
    auto2 = AutoProblematico(root, "Auto 2", "ignora_amarillo")
    auto3 = AutoProblematico(root, "Auto 3", "frena_en_verde")

    subject.attach(auto1)
    subject.attach(auto2)
    subject.attach(auto3)

    # Botones de colores reales
    tk.Button(root, text="Rojo", bg="red", fg="white", 
              command=lambda: subject.set_state("Rojo")).pack(pady=5)
    tk.Button(root, text="Amarillo", bg="yellow", 
              command=lambda: subject.set_state("Amarillo")).pack(pady=5)
    tk.Button(root, text="Verde", bg="green", fg="white", 
              command=lambda: subject.set_state("Verde")).pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
