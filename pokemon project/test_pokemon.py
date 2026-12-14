import unittest
from pokemon import Pokemon, type_effectiveness

class TestPokemon(unittest.TestCase):
    def test_pokemon_creation(self):
        pikachu = Pokemon("Pikachu", 100, 40, "Electric", "Thunderbolt")

        self.assertEqual(pikachu.name, "Pikachu")
        self.assertEqual(pikachu.hp, 100)
        self.assertEqual(pikachu.max_damage, 40)
        self.assertEqual(pikachu.pokemon_type, "Electric")
        self.assertEqual(pikachu.move, "Thunderbolt")

    def test_super_effective(self):
        self.assertEqual(type_effectiveness("Fire", "Grass"), 2)

    def test_not_very_effective(self):
        self.assertEqual(type_effectiveness("Fire", "Water"), 0.5)

    def test_normal_effectiveness(self):
        self.assertEqual(type_effectiveness("Fire", "Fighting"), 1)

    def test_immunity(self):
        self.assertEqual(type_effectiveness("Electric", "Ground"), 0)

    def test_normal_against_steel(self):
        self.assertEqual(type_effectiveness("Normal", "Steel"), 0.5)

    def test_water_against_rock(self):
        self.assertEqual(type_effectiveness("Water", "Rock"), 2)

    def test_electric_against_water(self):
        self.assertEqual(type_effectiveness("Electric", "Water"), 2)

if __name__ == "__main__":
    unittest.main()