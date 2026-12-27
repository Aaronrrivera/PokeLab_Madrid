from pokelab.equipo import (
    contar_pokemon,
    calcular_nivel_medio,
)

def test_contar_equipo_vacio():
    equipo = []
    resultado = contar_pokemon(equipo)
    assert resultado == 0

def test_contar_elementos_lista():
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
    resultado = contar_pokemon(equipo)
    assert resultado == 3 

def test_nivel_medio_vacio():

def test_pokemones_diferentes_niveles():