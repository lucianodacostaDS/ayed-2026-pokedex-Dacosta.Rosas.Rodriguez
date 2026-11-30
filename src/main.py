from src.config import TEMA
from src.dominio.pokedex import Pokedex, cadena_evolucion
from src.algoritmos.busqueda import busqueda_binaria, busqueda_lineal
from src.algoritmos.ordenamiento import ordenar_insercion, ordenar_seleccion
from src.persistencia.texto import cargar_pokedex_texto, guardar_pokedex_texto
from src.persistencia.binario import guardar_binario, cargar_binario, actualizar_registro
from src.dominio.equipo import Equipo
from src.tads.pila import Pila
from src.tads.cola import Cola
from src.excepciones import ArchivoInvalidoError, ColeccionLlenaError, PilaVaciaError, ColaVaciaError, ColeccionVaciaError

RUTA_BIN = "data/pokedex.bin"
POR_NOMBRE = lambda p: p.nombre.lower()
POR_HP = lambda p: p.hp

TEMAS = {
    "pokedex": "Pokédex",
    "recetario": "Recetario",
    "musica": "Biblioteca musical",
}


def pendiente():
    print("Todavía no está implementado. Completar en la entrega que corresponde.")


def mostrar_menu():
    nombre = TEMAS.get(TEMA, TEMA or "(sin tema)")
    print()
    print(f"=== {nombre} — AyED C2 2026 ===")
    print("1. Listar catálogo")
    print("2. Ver detalle")
    print("3. Buscar")
    print("4. Ordenar")
    print("5. Operación recursiva")
    print("6. Colección principal (equipo / menú / playlist)")
    print("7. Historial (pila)")
    print("8. Cola")
    print("9. Guardar / cargar archivos")
    print("0. Salir")


def pedir_id():
    texto = input("Id del Pokémon: ").strip()
    try:
        return int(texto)
    except ValueError:
        print("Ingresá un número entero.")
        return None


def listar_catalogo(dex):
    print("\n--- Catálogo de Pokémon ---")
    dex.listar()


def ver_detalle(dex):
    id_pokemon = pedir_id()
    if id_pokemon is None:
        return
    pokemon = dex.buscar(id_pokemon)
    if pokemon is None:
        print(f"No existe un Pokémon con id {id_pokemon}.")
    else:
        print(pokemon.resumen())

def buscar_pokemon(dex):
    print("\n--- Buscar Pokémon ---")
    print("1. Buscar por ID (lineal)")
    print("2. Buscar por Nombre (lineal)")
    print("3. Buscar por Nombre (binaria)")
    criterio = input("> ").strip()

    if criterio == "1":
        id_pokemon = pedir_id()
        if id_pokemon is None:
            return
        resultado = busqueda_lineal(dex.pokemons, id_pokemon, lambda p: p.id)
    elif criterio == "2":
        nombre = input("Nombre del Pokémon: ").strip().capitalize()
        resultado = busqueda_lineal(dex.pokemons, nombre, lambda p: p.nombre)
    elif criterio == "3":
        nombre = input("Nombre del Pokémon: ").strip().lower()
        # La binaria solo funciona si la lista está ordenada por lo que se busca.
        # El catálogo está ordenado por id, así que primero se ordena una copia
        # por nombre (inserción). Así nunca da un falso "no encontrado".
        print("Ordenando el catálogo por nombre para usar búsqueda binaria...")
        ordenados = ordenar_insercion(dex.pokemons, POR_NOMBRE)
        resultado = busqueda_binaria(ordenados, nombre, POR_NOMBRE)
    else:
        print("Opción inválida.")
        return

    if resultado is None:
        print("No se encontró ningún Pokémon con ese criterio.")
    else:
        print("¡Encontrado!")
        print(resultado.resumen())


def menu_archivos(dex):
    print("\n--- Guardar / cargar archivos ---")
    print("a) Cargar desde .txt")
    print("b) Guardar en .txt")
    print("c) Guardar en binario")
    print("d) Cargar desde binario")
    print("e) Cambiar el HP de un Pokémon por posición (acceso directo)")
    sub = input("> ").strip().lower()
    
    try:
        if sub == "a":
            dex.pokemons = cargar_pokedex_texto()
            print(f"Catálogo cargado: {len(dex.pokemons)} Pokémon.")
        elif sub == "b":
            guardar_pokedex_texto(dex.pokemons)
        elif sub == "c":    
            guardar_binario(RUTA_BIN, dex.pokemons)
        elif sub == "d":
            dex.pokemons = cargar_binario(RUTA_BIN)
            print(f"Catálogo cargado desde binario: {len(dex.pokemons)} Pokémon.")
        elif sub == "e":
            posicion = int(input("Posición del Pokémon (0 es el primero): "))
            pokemon = dex.pokemons[posicion]
            pokemon.hp = int(input(f"Nuevo HP para {pokemon.nombre}: "))
            actualizar_registro(RUTA_BIN, posicion, pokemon)
            
        else:
            print("Opción inválida.")

    except ArchivoInvalidoError as error:
        print(f"Archivo inválido: {error}")
    except (ValueError, IndexError):
        print("Posición inválida.")

def ordenar_catalogo(dex):
    print("\n--- Ordenar catálogo ---")
    print("Ordenar por: 1. Nombre  2. HP")
    criterio = input("> ").strip()
    if criterio == "1":
        clave, nombre_criterio = POR_NOMBRE, "nombre"
    elif criterio == "2":
        clave, nombre_criterio = POR_HP, "hp"
    else:
        print("Opción inválida.")
        return

    print("Algoritmo: 1. Selección  2. Inserción")
    algoritmo = input("> ").strip()
    if algoritmo == "1":
        dex.pokemons = ordenar_seleccion(dex.pokemons, clave)
        nombre_algoritmo = "selección"
    elif algoritmo == "2":
        dex.pokemons = ordenar_insercion(dex.pokemons, clave)
        nombre_algoritmo = "inserción"
    else:
        print("Opción inválida.")
        return

    print(f"Catálogo ordenado por {nombre_criterio} ({nombre_algoritmo}):")
    dex.listar()


def mostrar_cadena_evolucion(dex):
    id_pokemon = pedir_id()
    if id_pokemon is None:
        return
    cadena = cadena_evolucion(dex, id_pokemon)
    if not cadena:
        print(f"No existe un Pokémon con id {id_pokemon}.")
        return
    nombres = []
    for id_en_cadena in cadena:
        nombres.append(dex.buscar(id_en_cadena).nombre)
    print(" → ".join(nombres))

def menu_equipo(dex, equipo):
    print("\n--- Colección Principal (Equipo) ---")
    print("1. Agregar Pokémon al equipo")
    print("2. Listar equipo")
    sub = input("> ").strip()
    if sub == "1":
        id_pokemon = pedir_id()
        if id_pokemon is None: return
        pokemon = dex.buscar(id_pokemon)
        if pokemon is None:
            print("No existe ese Pokémon.")
            return
        try:
            equipo.agregar(pokemon)
            print(f"{pokemon.nombre} agregado al equipo.")
        except ColeccionLlenaError as e:
            print(f"Error: {e}")
    elif sub == "2":
        if equipo.pokemons:
            equipo.listar()
        else:
            print("El equipo está vacío.")

def menu_pila(pila):
    print("\n--- Historial (Pila) ---")
    print("1. Agregar acción al historial")
    print("2. Deshacer última acción (desapilar)")
    print("3. Ver tope")
    sub = input("> ").strip()
    try:
        if sub == "1":
            accion = input("Acción a guardar: ")
            pila.apilar(accion)
            print("Acción guardada.")
        elif sub == "2":
            accion = pila.desapilar()
            print(f"Deshecho: {accion}")
        elif sub == "3":
            print(f"Última acción: {pila.ver_tope()}")
    except PilaVaciaError as e:
        print(f"Error: {e}")

def menu_cola(cola):
    print("\n--- Cola ---")
    print("1. Encolar Pokémon")
    print("2. Desencolar Pokémon")
    print("3. Ver frente")
    sub = input("> ").strip()
    try:
        if sub == "1":
            nombre = input("Nombre del Pokémon a encolar: ")
            cola.encolar(nombre)
            print("Encolado.")
        elif sub == "2":
            print(f"Desencolado: {cola.desencolar()}")
        elif sub == "3":
            print(f"Frente de la cola: {cola.ver_frente()}")
    except ColaVaciaError as e:
        print(f"Error: {e}")


def main():
    if TEMA not in TEMAS:
        print("Seteá TEMA en src/config.py: 'pokedex', 'recetario' o 'musica'.")
        return

    dex = Pokedex()
    dex.cargar_datos_iniciales()
    
    equipo = Equipo()
    pila = Pila()
    cola = Cola()

    opcion = None
    while opcion != "0":
        mostrar_menu()
        opcion = input("> ").strip()
        if opcion == "0":
            print("Chau.")
        elif opcion == "1":
            listar_catalogo(dex)
        elif opcion == "2":
            ver_detalle(dex)
        elif opcion == "3":
            buscar_pokemon(dex)
        elif opcion == "4":
            ordenar_catalogo(dex)
        elif opcion == "5":
            mostrar_cadena_evolucion(dex)
        elif opcion == "6":
            menu_equipo(dex, equipo)
        elif opcion == "7":
            menu_pila(pila)
        elif opcion == "8":
            menu_cola(cola)
        elif opcion == "9":
            menu_archivos(dex)
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
