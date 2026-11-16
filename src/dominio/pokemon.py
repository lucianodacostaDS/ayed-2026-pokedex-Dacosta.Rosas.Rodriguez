class Pokemon:
    def __init__(self, id_, nombre, tipo1, tipo2, hp, ataque, defensa, velocidad, generacion):
        self.id = id_
        self.nombre = nombre
        self.tipo1 = tipo1
        self.tipo2 = tipo2
        self.hp = hp
        self.ataque = ataque
        self.defensa = defensa
        self.velocidad = velocidad
        self.generacion = generacion

    def resumen(self):
        return f"#{self.id} {self.nombre} Tipo: {self.tipo1} Ataque: {self.ataque} HP: {self.hp} Velocidad: {self.velocidad}"

    