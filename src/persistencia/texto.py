import os
from src.dominio.pokemon import Pokemon
from src.excepciones import ArchivoInvalidoError

RUTA_TXT = "DATA/pokedex.txt"

def cargar_pokedex_texto(ruta=RUTA_TXT):
    """
    Lee el archivo de texto usando solo la biblioteca estándar de Python.
    """
    if not os.path.exists(ruta):
        return []

    pokemones = []
    
    try:
        with open(ruta, mode='r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            
            # Si el archivo está vacío, devolvemos lista vacía
            if not lineas:
                return pokemones
                
            # Saltamos la primera línea (el encabezado)
            for linea in lineas[1:]:
                # Limpiamos los saltos de línea (\n) y espacios
                linea = linea.strip()
                
                # Si la línea está vacía, la saltamos
                if not linea:
                    continue
                
                # Separamos por coma
                datos = linea.split(',')
                
                # Validamos que tenga la cantidad de columnas correctas (9)
                if len(datos) != 9:
                    raise ArchivoInvalidoError(f"Línea con {len(datos)} campos (se esperaban 9): {linea}")
                
                # Convertimos los datos a los tipos correctos
                id_ = int(datos[0])
                nombre = datos[1]
                tipo1 = datos[2]
                tipo2 = datos[3] # Puede ser vacío ""
                hp = int(datos[4])
                ataque = int(datos[5])
                defensa = int(datos[6])
                velocidad = int(datos[7])
                generacion = int(datos[8])
                
                # Creamos el objeto
                pokemon = Pokemon(id_, nombre, tipo1, tipo2, hp, ataque, defensa, velocidad, generacion)
                pokemones.append(pokemon)

    except ArchivoInvalidoError:   
        raise                         
    except Exception as e:
        print(f"Error al leer el archivo de texto: {e}")
        
    return pokemones


def guardar_pokedex_texto(pokemones, ruta=RUTA_TXT):
    """
    Guarda la lista de Pokemon en el archivo de texto.
    """
    try:
        with open(ruta, mode='w', encoding='utf-8') as archivo:
            # Escribimos el encabezado manualmente
            archivo.write("id,nombre,tipo1,tipo2,hp,ataque,defensa,velocidad,generacion\n")
            
            for p in pokemones:
                # Armamos la lista de strings con los datos
                datos = [
                    str(p.id),
                    p.nombre,
                    p.tipo1,
                    p.tipo2,
                    str(p.hp),
                    str(p.ataque),
                    str(p.defensa),
                    str(p.velocidad),
                    str(p.generacion)
                ]
                
                # Los unimos con comas y agregamos el salto de línea
                linea = ",".join(datos) + "\n"
                archivo.write(linea)
                
        print(f"Catálogo guardado con éxito en {ruta}")
        
    except Exception as e:
        print(f"Error al guardar el archivo de texto: {e}")
