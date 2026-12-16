
from pokelab.equipo import calcular_nivel_medio, contar_pokemon, registrar_pokemon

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

mostrar_equipo(equipo)

nivel_medio = calcular_nivel_medio(equipo)

print(f"Número de integrantes: {contar_pokemon(equipo)}")
print(f"Nivel medio: {nivel_medio:.2f}")


registrar_pokemon(equipo,"Eevee", "Normal", 20, 55)

print(resultado)