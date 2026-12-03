
from pokelab.equipo import mostrar_equipo, calcular_nivel_medio, contar_pokemon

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
