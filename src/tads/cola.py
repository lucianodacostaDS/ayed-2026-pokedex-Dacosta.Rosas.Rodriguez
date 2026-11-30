from src.tads.lista_enlazada import ListaEnlazada
from src.excepciones import ColaVaciaError

class Cola:
    """TAD cola implementado sobre ListaEnlazada."""

    def __init__(self):
        self.lista = ListaEnlazada()

    def encolar(self, dato):
        # Encolar es agregar al final
        self.lista.insertar_al_final(dato)

    def desencolar(self):
        if self.esta_vacia():
            raise ColaVaciaError("No se puede desencolar: la cola está vacía.")
        # Desencolar es sacar el primero
        return self.lista.eliminar_al_inicio()

    def ver_frente(self):
        if self.esta_vacia():
            raise ColaVaciaError("No hay frente: la cola está vacía.")
        return self.lista.obtener_primero()

    def esta_vacia(self):
        return self.lista.esta_vacia()
