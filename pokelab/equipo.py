from typing import Optional

def calcular_nivel_medio(equipo: list) -> float:
    """Calcula el nivel medio de los Pokémon en el equipo."""
    if len(equipo) == 0:
        return 0.0

    nivel_medio = sum(
        pokemon["nivel"] for pokemon in equipo
    ) / len(equipo)

    return nivel_medio

def contar_pokemon(equipo: list) -> int:
    """Cuenta el número de Pokémon en el equipo."""
    return len(equipo)

def buscar_pokemon(equipo: list, nombre: str) -> Optional[dict]:
    """Busca un Pokémon por nombre en el equipo."""
    for pokemon in equipo:
        if pokemon["nombre"].lower() == nombre.lower():
            return pokemon
    return None

def obtener_pokemon_mayor_nivel(equipo: list) -> Optional[dict]:
    """Obtiene el Pokémon con el mayor nivel en el equipo."""
    if len(equipo) == 0:
        return None
    else:
        return max(equipo, key=lambda pokemon: pokemon["nivel"])

def obtener_total_ps(equipo: list) -> int:
    """Obtiene el total de PS de todos los Pokémon en el equipo."""
    return sum(pokemon["ps"] for pokemon in equipo)

def registrar_pokemon(equipo: list, nombre: str, tipo: str, nivel: int, ps: int):
    """Registra un nuevo Pokémon en el equipo."""
    if len(equipo) >=6:
        return("No se puede registrar más Pokémon. El equipo ya tiene 6 integrantes.")
    if nivel <1 or nivel >100:
        return("El nivel debe de estar entre 1 y 100.")
    if ps <=0:
        return("Los PS deben de ser mayores a cero.")
    if buscar_pokemon(equipo, nombre) is not None:
        return(f"Ya existe un pokémon con el nombre {nombre} en el equipo.")
    if all(isinstance(arg, str) for arg in [nombre, tipo]) and isinstance(nivel, int) and isinstance(ps, int):
        nuevo_pokemon = {
            "nombre": nombre,
            "tipo": tipo,
            "nivel": nivel,
            "ps": ps
        }
        equipo.append(nuevo_pokemon)
        print(f"Pokémon {nombre} registrado correctamente.")
        return True

def eliminar_pokemon(equipo: list, nombre: str):
    """Elimina un Pokémon del equipo por nombre."""
    pokemon = buscar_pokemon(equipo, nombre)
    if pokemon is None:
        return(f"No se ha podido eliminar el Pokémon {nombre}. No existe en el equipo.")
    else:
        equipo.remove(pokemon)
        return(f"Pokémon {nombre} eliminado correctamente del equipo.")
