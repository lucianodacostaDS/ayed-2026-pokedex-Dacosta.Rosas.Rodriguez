import struct
import os
from src.dominio.pokemon import Pokemon
from src.excepciones import ArchivoInvalidoError

FORMATO_HEADER = "4s 1s I"
TAMANO_HEADER = struct.calcsize(FORMATO_HEADER)
MAGIA = b'AYED'
TEMA_POKEDEX = b'P'

FORMATO_REGISTRO = "I 20s 12s 12s H H H H H"
TAMANO_REGISTRO = struct.calcsize(FORMATO_REGISTRO)

def guardar_binario(ruta, items):
    """Guarda la lista de items en un archivo binario con header."""
    try:
        with open(ruta, mode='wb') as archivo:
            cantidad = len(items)
            header_packed = struct.pack(FORMATO_HEADER, MAGIA, TEMA_POKEDEX, cantidad)
            archivo.write(header_packed)

            for item in items:
                registro_packed = struct.pack(
                    FORMATO_REGISTRO,
                    item.id,
                    item.nombre.encode('utf-8'),
                    item.tipo1.encode('utf-8'),
                    item.tipo2.encode('utf-8'),
                    item.hp,
                    item.ataque,
                    item.defensa,
                    item.velocidad,
                    item.generacion
                )
                archivo.write(registro_packed)
        print(f"Archivo binario guardado con éxito en {ruta}")
    except Exception as e:
        print(f"Error al guardar binario: {e}")


def cargar_binario(ruta):
    if not os.path.exists(ruta):
        return []

    items = []
    try:
        with open(ruta, mode='rb') as archivo:
            header_bytes = archivo.read(TAMANO_HEADER)
            if len(header_bytes) < TAMANO_HEADER:
                raise ArchivoInvalidoError("El archivo binario está incompleto (falta el header).")

            magia, tema, cantidad = struct.unpack(FORMATO_HEADER, header_bytes)

            if magia != MAGIA:
                raise ArchivoInvalidoError(f"Magia incorrecta: {magia}. Se esperaba {MAGIA}.")
            if tema != TEMA_POKEDEX:
                raise ArchivoInvalidoError(f"Tema incorrecto: {tema}. Se esperaba {TEMA_POKEDEX}.")

            for _ in range(cantidad):
                registro_bytes = archivo.read(TAMANO_REGISTRO)
                if len(registro_bytes) < TAMANO_REGISTRO:
                    raise ArchivoInvalidoError("El archivo está cortado. Faltan registros.")
                
                datos = struct.unpack(FORMATO_REGISTRO, registro_bytes)

                id_ = datos[0]
                nombre = datos[1].decode('utf-8').rstrip('\x00')
                tipo1 = datos[2].decode('utf-8').rstrip('\x00')
                tipo2 = datos[3].decode('utf-8').rstrip('\x00')
                hp = datos[4]
                ataque = datos[5]
                defensa = datos[6]
                velocidad = datos[7]
                generacion = datos[8]

                p = Pokemon(id_, nombre, tipo1, tipo2, hp, ataque, defensa, velocidad, generacion)
                items.append(p)

    except ArchivoInvalidoError:                            
        raise                                              
    except Exception as e:
        print(f"Error inesperado al leer binario: {e}")
    

    return items


def actualizar_registro(ruta, posicion, item):
    try:
        with open(ruta, mode='r+b') as archivo:
            offset = TAMANO_HEADER + (posicion * TAMANO_REGISTRO)
            archivo.seek(offset)
            registro_packed = struct.pack(
                FORMATO_REGISTRO,
                item.id,
                item.nombre.encode('utf-8'),
                item.tipo1.encode('utf-8'),
                item.tipo2.encode('utf-8'),
                item.hp,
                item.ataque,
                item.defensa,
                item.velocidad,
                item.generacion
            )
            
            archivo.write(registro_packed)
        print(f"Registro en la posición {posicion} actualizado con éxito.")
    except Exception as e:
        print(f"Error al actualizar el registro: {e}")