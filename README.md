# TP integrador — AyED C2 2026

Repositorio del grupo. Partir de este esqueleto. No borrar la estructura de `src/` ni de `docs/`.

## Integrantes

| Nombre | Mail | GitHub |
| --- | --- | --- |
| Luciano Dacosta | ldacostacienciadedatos@gmail.com | lucianodacostaDS |
| Lautaro Rodríguez | lautyrodriguez25@gmail.com | Lautaro-rdrgz |

**Tema elegido:** Pokédex

## Cómo ejecutar

Desde la raíz del repo, con Python 3.10 o superior:

```text
python -m src.main
```

En Windows, si `python` no anda: `py -3 -m src.main`.

Solo biblioteca estándar. No hay `requirements.txt` a propósito.

## Qué hace el programa

Pokédex por consola con 12 Pokémon de ejemplo (el catálogo completo de la cátedra, 70, se carga desde `data/pokedex.txt` con la opción 9).

| Opción | Qué hace |
| --- | --- |
| 1 | Listar catálogo |
| 2 | Ver detalle por id |
| 3 | Buscar: lineal por id o nombre, binaria por nombre (ordena antes) |
| 4 | Ordenar por nombre o HP, con selección o inserción |
| 5 | Cadena de evolución (recursiva) |
| 6 | Equipo (máximo 6 Pokémon): agregar y listar |
| 7 | Historial (pila): apilar, desapilar, ver tope |
| 8 | Cola: encolar, desencolar, ver frente |
| 9 | Guardar / cargar en .txt y binario, y modificar un registro por posición |
| 0 | Salir |

## Limitaciones

- El iterador propio de `ListaEnlazada` (`__iter__`) no está implementado: la opción 1 lista recorriendo la `list` del catálogo.
- El equipo (opción 6) guarda los Pokémon en una `list` de Python, no en `ListaEnlazada`, y solo permite agregar y listar: no hay baja ni modificación, y no se guarda en archivo (ABM persistente pendiente).
- `insertar_ordenado`, `eliminar` y `buscar` de `ListaEnlazada` no están implementados.
- El protocolo de pruebas P01–P15 se corrió en E4 y E5; no se volvió a correr completo para E6.

## Entregas

Cada vencimiento se marca con un tag. Ver `GIT.md`.

| Tag | Vence |
| --- | --- |
| `preentrega` (opcional, solo repo) | domingo 30-ago-2026 23:59 |
| `entrega-1` | domingo 06-sep-2026 23:59 |
| `entrega-2` | domingo 20-sep-2026 23:59 |
| `entrega-3` | domingo 04-oct-2026 23:59 |
| `entrega-4` | domingo 01-nov-2026 23:59 |
| `entrega-5` | domingo 15-nov-2026 23:59 |
| `entrega-6` | domingo 22-nov-2026 23:59 |

Defensa oral (reemplaza el 2do parcial): 25 y 27-nov-2026.

La cátedra corrige el **tag**, no el último commit suelto de `main`.

El grupo se avisa por mail a diego.ambrossio@unab.edu.ar **y** angel.bianco@unab.edu.ar. Ver `GIT.md`.
