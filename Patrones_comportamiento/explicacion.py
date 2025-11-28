# ------------------------------------------------------------
# EXPLICACIÓN DEL PATRÓN OBSERVER, ANTIPATRÓN Y NO USO
# ------------------------------------------------------------
# Este archivo no es para ejecutar la interfaz gráfica,
# sino para mostrar en clase cómo se implementa cada escenario
# en código Python. Está dividido en tres secciones:
# 1. Patrón Observer correcto
# 2. Antipatrón Observer (mal uso)
# 3. No uso del patrón Observer
# ------------------------------------------------------------

# ============================================================
# 1. PATRÓN OBSERVER CORRECTO
# ============================================================

class Subject:
    """El SUJETO (ejemplo: semáforo) mantiene una lista de observadores (autos)."""
    def __init__(self):
        self._observers = []   # <- Aquí guardamos los observadores
        self._state = None     # <- Estado actual del semáforo

    def attach(self, observer):
        """Agregamos un observador a la lista."""
        self._observers.append(observer)

    def set_state(self, state):
        """Cuando el semáforo cambia de estado, se guarda y se notifica."""
        self._state = state
        self.notify()          # <- AQUÍ SE IMPLEMENTA EL PATRÓN: avisar a todos

    def notify(self):
        """Recorre la lista de observadores y les dice que actualicen su estado."""
        for obs in self._observers:
            obs.update(self._state)   # <- Cada observador reacciona automáticamente

class AutoCorrecto:
    """Un observador que reacciona correctamente al semáforo."""
    def update(self, state):
        if state == "Rojo":
            print("🚗 Frenando...")     # <- Reacción correcta
        elif state == "Amarillo":
            print("🚗 Precaución ⚠️")  # <- Reacción correcta
        else:
            print("🚗 Avanzando ✅")   # <- Reacción correcta

# Uso del patrón:
# subject = Subject()
# subject.attach(AutoCorrecto())
# subject.set_state("Rojo")   # Todos los autos reaccionan automáticamente

# ============================================================
# 2. ANTIPATRÓN OBSERVER (MAL USO)
# ============================================================

class AutoProblematico:
    """Un observador que reacciona MAL al semáforo."""
    def update(self, state):
        if state == "Rojo":
            print("🚗 ¡Acelerando en Rojo! ❌")   # <- ERROR: lógica incorrecta
        elif state == "Amarillo":
            print("🚗 Ignorando precaución ❌")   # <- ERROR: lógica incorrecta
        else:
            print("🚗 Frenando en Verde ❌")      # <- ERROR: lógica incorrecta

# Explicación:
# - Aquí el patrón Observer sigue existiendo (el sujeto notifica a los observadores).
# - PERO la lógica dentro de los observadores está mal diseñada.
# - Resultado: los autos hacen lo contrario de lo que deberían.
# - Esto es un ANTIPATRÓN: usar el patrón pero con un diseño incorrecto.

# ============================================================
# 3. NO USO DEL PATRÓN OBSERVER
# ============================================================

class Semaforo:
    """Un semáforo que cambia de estado, pero NO notifica a nadie."""
    def __init__(self):
        self.state = "Verde"

    def set_state(self, state):
        self.state = state     # <- Solo guarda el estado, no avisa a nadie

class AutoManual:
    """Un auto que tiene que CONSULTAR manualmente el semáforo."""
    def mirar_semaforo(self, semaforo):
        """El auto revisa el estado por sí mismo (no recibe notificación)."""
        if semaforo.state == "Rojo":
            print("🚗 Frenando... (pero solo porque miró manualmente)")
        elif semaforo.state == "Amarillo":
            print("🚗 Precaución ⚠️ (pero solo porque miró manualmente)")
        else:
            print("🚗 Avanzando ✅ (pero solo porque miró manualmente)")

# Uso sin patrón:
# semaforo = Semaforo()
# auto = AutoManual()
# semaforo.set_state("Rojo")
# auto.mirar_semaforo(semaforo)   # <- El auto tiene que consultar manualmente

# ============================================================
# CONCLUSIÓN
# ============================================================
# - En el PATRÓN, el comando clave es notify(): el sujeto avisa a todos.
# - En el ANTIPATRÓN, notify() existe, pero la lógica de los observadores es incorrecta.
# - En el NO USO, no existe notify(); los observadores tienen que consultar manualmente.
# ------------------------------------------------------------
