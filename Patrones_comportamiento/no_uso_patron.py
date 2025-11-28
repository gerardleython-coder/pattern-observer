import tkinter as tk
import random

# -------------------------
# No uso del patrón Observer
# -------------------------
# Los autos no reaccionan automáticamente. El usuario debe presionar "Mirar semáforo"
# y solo un auto (aleatorio) actualiza su estado, mostrando que no todos lo vieron.

class Semaforo:
    def __init__(self):
        self.state = "Verde"

    def set_state(self, state):
        self.state = state

def main():
    root = tk.Tk()
    root.title("No uso del patrón - Semáforo y Autos")
    root.geometry("500x400")

    semaforo = Semaforo()

    # Crear tres autos
    autos = [
        tk.Label(root, text="Auto 1: Avanzando ✅", font=("Arial", 14)),
        tk.Label(root, text="Auto 2: Avanzando ✅", font=("Arial", 14)),
        tk.Label(root, text="Auto 3: Avanzando ✅", font=("Arial", 14))
    ]
    for auto in autos:
        auto.pack(pady=5)

    def mirar_semaforo():
        # Selecciona un auto aleatorio que "mira" el semáforo
        auto = random.choice(autos)
        if semaforo.state == "Rojo":
            auto.config(text="🚗 Frenando...")
        elif semaforo.state == "Amarillo":
            auto.config(text="🚗 Precaución ⚠️")
        else:
            auto.config(text="🚗 Avanzando ✅")

    # Botones para cambiar el semáforo
    tk.Button(root, text="Rojo", bg="red", fg="white", command=lambda: semaforo.set_state("Rojo")).pack(pady=5)
    tk.Button(root, text="Amarillo", bg="yellow", command=lambda: semaforo.set_state("Amarillo")).pack(pady=5)
    tk.Button(root, text="Verde", bg="green", fg="white", command=lambda: semaforo.set_state("Verde")).pack(pady=5)

    # Botón para "mirar" el semáforo (solo un auto lo ve)
    tk.Button(root, text="Mirar semáforo", command=mirar_semaforo).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
