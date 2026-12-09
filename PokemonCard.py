from dataclasses import dataclass

@dataclass(frozen=True)
class PokemonCard:
    species: str
    level: int

    def __str__(self):
        return f"{self.species} Lv.{self.level}"


print(str(PokemonCard('Abra', 5)))  # → 'Abra Lv.5'
print(len({PokemonCard('Abra', 5), PokemonCard('Abra', 5), PokemonCard('Abra', 6)}))  # → 2