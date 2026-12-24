from pokelab.equipo import (
    buscar_pokemon,
    calcular_nivel_medio,
    contar_pokemon,
    eliminar_pokemon,
    obtener_pokemon_mayor_nivel,
    obtener_total_ps,
    registrar_pokemon,
)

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

equipo = [
    {
        "nombre": "Zoroark",
        "tipo": "Siniestro",
        "nivel": 45,
        "ps": 85
    },
    {
        "nombre": "Pikachu",
        "tipo": "Eléctrico",
        "nivel": 30,
        "ps": 60
    },
    {
        "nombre": "Bulbasaur",
        "tipo": "Planta/Veneno",
        "nivel": 25,
        "ps": 50
    }
]

print(buscar_pokemon(equipo, "Pikachu"))
print(buscar_pokemon(equipo, "pikachu"))
print(buscar_pokemon(equipo, " PIKACHU "))
print(buscar_pokemon(equipo, "Mewtwo"))

resultado = registrar_pokemon(equipo,"Eevee", "Normal", 20, 55)

resultado_duplicado = registrar_pokemon(equipo,"Eevee", "Normal", 20, 55)

print(resultado)
print(resultado_duplicado)

resultado_eliminacion = eliminar_pokemon(equipo, "Pikachu")
print(resultado_eliminacion)

resultado_eliminacion_prueba = eliminar_pokemon(equipo, "Charizard")
print(resultado_eliminacion_prueba)

nivel_medio = calcular_nivel_medio(equipo)

print(f"Número de integrantes: {contar_pokemon(equipo)}")
print(f"Nivel medio: {nivel_medio:.2f}")

pokemon_mayor_nivel = obtener_pokemon_mayor_nivel(equipo)
if pokemon_mayor_nivel is not None:
    mostrar_pokemon(pokemon_mayor_nivel)

ps_total = obtener_total_ps(equipo)
print(f"PS totales: {ps_total}")

print("\nEquipo actualizado:")

mostrar_equipo(equipo)
