
def mostrar_pokemon(pokemon):
    print("=" * 40)
    print(f"Nombre: {pokemon["nombre"]}")
    print(f"Tipo: {pokemon["tipo"]}")
    print(f"Nivel: {pokemon["nivel"]}")
    print(f"PS: {pokemon["ps"]}")
    print("=" * 40)


def mostrar_equipo(equipo):
    for pokemon in equipo:
        mostrar_pokemon(pokemon)


def calcular_nivel_medio(equipo):
    if len(equipo) == 0:
        return 0

    nivel_medio = sum(
        pokemon["nivel"] for pokemon in equipo
    ) / len(equipo)

    return nivel_medio

def contar_pokemon(equipo):
    return len(equipo)

def buscar_pokemon(equipo, nombre):
    for pokemon in equipo:
        if pokemon["nombre"].lower() == nombre.lower():
            return pokemon
    return None

def obtener_pokemon_mayor_nivel(equipo):
    if len(equipo) == 0:
        return None
    else:
        return max(equipo, key=lambda pokemon: pokemon["nivel"])

def obtener_total_ps(equipo):
    return sum(pokemon["ps"] for pokemon in equipo)


def registrar_pokemon(equipo, nombre, tipo, nivel, ps):
    if len(equipo) >=6:
        print("No se puede registrar más Pokémon. El equipo ya tiene 6 integrantes.")
        return False
    if nivel <1 or nivel >100:
        print("El nivel debe de estar entre 1 y 100.")
        return False
    if ps <=0:
        print("Los PS deben de ser mayores a cero.")
        return False
    if buscar_pokemon(equipo, nombre) is not None:
        print(f"Ya existe un pokémon con el nombre {nombre} en el equipo.")
        return False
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
    

def eliminar_pokemon(equipo, nombre):
    pokemon = buscar_pokemon(equipo, nombre)
    if pokemon is None:
        print(f"No se ha podido eliminar el Pokémon {nombre}. No existe en el equipo.")
        return False
    else:
        equipo.remove(pokemon)
        print(f"Pokémon {nombre} eliminado correctamente del equipo.")
        return True