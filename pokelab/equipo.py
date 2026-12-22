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
    nombre_normalizado = nombre.strip().casefold()
    for pokemon in equipo:
        nombre_pokemon = pokemon["nombre"].strip().casefold()
        if nombre_normalizado == nombre_pokemon:
            return pokemon
    return None

def obtener_pokemon_mayor_nivel(equipo: list) -> Optional[dict]:
    """Obtiene el Pokémon con el mayor nivel en el equipo."""
    if len(equipo) == 0:
        return None
    
    return max(equipo, key=lambda pokemon: pokemon["nivel"])

def obtener_total_ps(equipo: list) -> int:
    """Obtiene el total de PS de todos los Pokémon en el equipo."""
    return sum(pokemon["ps"] for pokemon in equipo)

def registrar_pokemon(equipo: list, nombre: str, tipo: str, nivel: int, ps: int) -> tuple[bool, str]:
    """Registra un nuevo Pokémon en el equipo."""
    if not isinstance(nombre, str):
        return (False, "el nombre debe de ser un texto.")
    
    if not isinstance(tipo, str):
        return (False, "el tipo debe de ser un texto.")

    if type(nivel) is not int:
        return (False, "El nivel debe de ser un número entero.")

    if type(ps) is not int:
        return(False, "Los PS deben de ser un número entero.")
    
    if nivel <1 or nivel >100:
        return(False, "El nivel debe estar entre 1 y 100." )
    
    if ps <= 0:
        return(False, "Los PS deben ser mayores que cero." )
    
    nombre = nombre.strip()
    tipo = tipo.strip()

    if not nombre:
        return (False, "El nombre no puede estar vacío.")
    
    if not tipo:
        return(False, "El tipo no puede estar vacío.")

    if buscar_pokemon(equipo, nombre) is not None:
        return(False, "El pokemón ya existe.")

    if len(equipo) >=6:
        return(False, "El equipo esta lleno.")

    nuevo_pokemon = {
        "nombre": nombre,
        "tipo": tipo,
        "nivel": nivel,
        "ps": ps
    }

    equipo.append(nuevo_pokemon)
    return(True, f"Pokémon {nombre} registrado correctamente.")

def eliminar_pokemon(equipo: list, nombre: str) -> tuple[bool, str]:
    """Elimina un Pokémon del equipo por nombre."""
    if not isinstance(nombre, str):
        return (False, "el nombre debe de ser un texto.")
    
    pokemon = buscar_pokemon(equipo, nombre)
    
    if pokemon is None:
        return(False, f"No se ha podido eliminar el Pokémon {nombre}, no existe en el equipo.")
    else:
        equipo.remove(pokemon)
        return(True, f"El pokémon {nombre} ha sido eliminado correctamente del equipo.")
