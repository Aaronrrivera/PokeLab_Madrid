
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