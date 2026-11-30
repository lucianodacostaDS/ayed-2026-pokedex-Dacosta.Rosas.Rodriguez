from src.tads.lista_enlazada import ListaEnlazada
from src.excepciones import PilaVaciaError

class Pila:

    def __init__(self):
        self.lista = ListaEnlazada()

    def apilar(self, dato):
        self.lista.insertar_al_inicio(dato)

    def desapilar(self):
        if self.esta_vacia():
            raise PilaVaciaError("No se puede desapilar: la pila está vacía.")
        return self.lista.eliminar_al_inicio()

    def ver_tope(self):
        if self.esta_vacia():
            raise PilaVaciaError("No hay tope: la pila está vacía.")
        return self.lista.obtener_primero()

    def esta_vacia(self):
        return self.lista.esta_vacia()
