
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

'''
Integración en main.py
Cuando las cuatro funciones estén terminadas y revisadas, tendrás que:
1. Importarlas desde pokelab.equipo.
2. Mostrar el Pokémon con mayor nivel.
3. Mostrar los PS totales.
4. Registrar un Pokémon nuevo.
5. Mostrar el equipo actualizado.
6. Eliminar uno de los Pokémon.
7. Volver a mostrar el equipo para comprobar el resultado.
'''
