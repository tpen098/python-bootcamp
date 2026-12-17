import json
import random
from enum import Enum
from pathlib import Path
from typing import Optional

DATA_DIR = Path(__file__).parent


class NoMorePP(ValueError):
    """Raised when there is no more PP for a move."""
    pass


class MoveMiss(ValueError):
    """Raised when a move misses."""
    pass


class Type(Enum):
    NORMAL = "Normal"
    FIRE = "Fire"
    WATER = "Water"
    ELECTRIC = "Electric"
    GRASS = "Grass"
    ICE = "Ice"
    FIGHTING = "Fighting"
    POISON = "Poison"
    GROUND = "Ground"
    FLYING = "Flying"
    PSYCHIC = "Psychic"
    BUG = "Bug"
    ROCK = "Rock"
    GHOST = "Ghost"
    DRAGON = "Dragon"
    DARK = "Dark"
    STEEL = "Steel"
    FAIRY = "Fairy"


class Move:
    """Represents a Pokémon move."""

    PHYSICAL_TYPES = {
        Type.NORMAL, Type.FIGHTING, Type.FLYING, Type.POISON, Type.GROUND,
        Type.ROCK, Type.BUG, Type.STEEL, Type.ICE, Type.DRAGON, Type.DARK
    }

    def __init__(self, name: str, type_: str, power: int, pp: int, accuracy: int = 100):
        self.name = name
        self.type = type_
        self.power = power
        self.pp = pp
        self.accuracy = accuracy

    @property
    def usable(self) -> bool:
        return self.pp > 0

    @property
    def is_physical_type(self) -> bool:
        return Type(self.type) in self.PHYSICAL_TYPES

    def hits(self) -> bool:
        return random.random() * 100 < self.accuracy

    def effectiveness(self, target_types: list[str], type_chart: dict) -> float:
        multiplier = 1.0
        matchups = type_chart.get(self.type, {})
        for target_type in target_types:
            multiplier *= matchups.get(target_type, 1.0)
        return multiplier

    @classmethod
    def from_dict(cls, move: dict[str, int | str]) -> 'Move':
        return cls(
            name=move["ename"],
            type_=move["type"],
            power=move.get("power", 0) or 0,
            pp=move.get("pp", 0) or 0,
            accuracy=100 if move.get("accuracy") is None else move["accuracy"],
        )


class Pokemon:
    def __init__(
            self,
            name: str,
            types: list[str],
            hp: int,
            attack: int,
            defense: int,
            sp_attack: int,
            sp_defense: int,
            speed: int,
            moves: Optional[list[Move]] = None
    ):
        self.name = name
        self.types = types
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.moves = moves or []

    def can_damage(self, other: 'Pokemon', type_chart: dict) -> bool:
        for move in self.moves:
            if move.usable and move.power > 0 and move.accuracy > 0:
                if move.effectiveness(other.types, type_chart) > 0:
                    return True
        return False

    def use(self, move: Move, other: 'Pokemon', type_chart: Optional[dict] = None) -> None:
        if not move.usable:
            raise NoMorePP()

        move.pp -= 1
        if not move.hits():
            raise MoveMiss()

        stat = self.attack if move.is_physical_type else self.sp_attack
        defense = other.defense if move.is_physical_type else other.sp_defense
        damage = move.power * stat / defense

        # The basic exercise uses raw damage. The full battle adds type matchups and variation.
        if type_chart is not None:
            multiplier = move.effectiveness(other.types, type_chart)
            damage *= multiplier * random.uniform(0.85, 1.15)
            if multiplier > 1:
                print("It's super effective! (ง🔥Д🔥)ง")
            elif multiplier < 1:
                print("It's not very effective... (－‸ლ)")

        other.hp -= damage

    def regenerate(self, amount: int = 20) -> int:
        regen = min(amount, self.max_hp - self.hp)
        self.hp += regen
        return regen

    @property
    def knocked_out(self) -> bool:
        return self.hp <= 0

    @classmethod
    def from_dict(cls, pokemon: dict[str, int | str | dict], moves: Optional[list[Move]] = None) -> 'Pokemon':
        return cls(
            name=pokemon['name']['english'],
            types=pokemon['type'],
            hp=pokemon['base']['HP'],
            attack=pokemon['base']['Attack'],
            defense=pokemon['base']['Defense'],
            sp_attack=pokemon['base']['Sp. Attack'],
            sp_defense=pokemon['base']['Sp. Defense'],
            speed=pokemon['base']['Speed'],
            moves=moves
        )


class Battle:
    def __init__(self, player: Pokemon, type_chart: dict):
        self.player = player
        self.enemy = random_pokemon()
        self.type_chart = type_chart

    def player_turn(self):
        print(f"\nYour Pokémon: {self.player.name} (HP: {round(self.player.hp, 1)})")
        print(f"Enemy Pokémon: {self.enemy.name} (HP: {round(self.enemy.hp, 1)})")

        usable_moves = [m for m in self.player.moves if m.usable]

        if not usable_moves:
            print(f"{self.player.name} has no usable moves and skips a turn!")
            return

        print("\nChoose your move:")
        for i, move in enumerate(self.player.moves):
            print(
                f"{i + 1}. {move.name} (Type: {move.type}, PP: {move.pp}, Power: {move.power}, Acc: {move.accuracy}%)")

        while True:
            try:
                choice = int(input("Enter move number: ")) - 1
            except ValueError:
                print("Please enter a valid number.")
                continue

            if not 0 <= choice < len(self.player.moves):
                print("Invalid move number.")
                continue

            selected_move = self.player.moves[choice]
            if not selected_move.usable:
                print("That move has no more PP!")
                continue

            print(f"\n{self.player.name} used {selected_move.name}!")
            try:
                self.player.use(selected_move, self.enemy, self.type_chart)
            except MoveMiss:
                print(f"{self.player.name}'s move missed!")
            return

    def enemy_turn(self):
        usable_moves = [m for m in self.enemy.moves if m.usable]
        if not usable_moves:
            print(f"\nEnemy {self.enemy.name} has no usable moves!")
            return

        move = random.choice(usable_moves)
        print(f"\nEnemy {self.enemy.name} used {move.name}!")
        try:
            self.enemy.use(move, self.player, self.type_chart)
        except MoveMiss:
            print(f"Enemy {self.enemy.name}'s {move.name} missed!")

    def run(self) -> bool:
        """Return True only when the player wins and can face another opponent."""
        print(f"\nA wild {self.enemy.name} appeared!\n")
        while not self.enemy.knocked_out and not self.player.knocked_out:
            player_can_attack = self.player.can_damage(self.enemy, self.type_chart)
            enemy_can_attack = self.enemy.can_damage(self.player, self.type_chart)
            if not player_can_attack and not enemy_can_attack:
                print("Neither Pokémon can deal damage. It's a draw!")
                return False

            self.player_turn()
            if self.enemy.knocked_out:
                print(f"\nEnemy {self.enemy.name} fainted! You win!")
                return True
            self.enemy_turn()
            if self.player.knocked_out:
                print(f"\n{self.player.name} fainted! You lose!")
        return False


def available_moves(moves_database: list[Move], types: list[str]) -> list[Move]:
    # This simulator only implements attacks with a damage value.
    return [
        move for move in moves_database
        if move.type in types and move.usable and move.power > 0 and move.accuracy > 0
    ]


def load_moves(filepath: str | Path = DATA_DIR / "moves.json") -> list[Move]:
    with open(filepath, encoding='utf-8') as file:
        return [Move.from_dict(move) for move in json.load(file)]


def load_pokemon(filepath: str | Path = DATA_DIR / "pokedex.json") -> list[Pokemon]:
    with open(filepath, encoding='utf-8') as file:
        return [Pokemon.from_dict(p) for p in json.load(file)]


def load_type_chart(filepath: str | Path = DATA_DIR / "type_chart.json") -> dict:
    with open(filepath, encoding="utf-8") as file:
        return json.load(file)


def random_pokemon(move_db_fp: str | Path = DATA_DIR / "moves.json",
                   poke_db_fp: str | Path = DATA_DIR / "pokedex.json") -> Pokemon:
    pokemon_database = load_pokemon(poke_db_fp)
    move_database = load_moves(move_db_fp)
    pokemon = random.choice(pokemon_database)
    compatible_moves = available_moves(move_database, pokemon.types)
    move_count = random.randint(4, 6)
    pokemon.moves = random.sample(compatible_moves, k=min(move_count, len(compatible_moves)))
    return pokemon


def battle(player: Pokemon) -> bool:
    return Battle(player, load_type_chart()).run()


def main():
    print("Welcome to the Python Pokémon Battle Simulator!")

    move_database = load_moves()
    pokemon_database = load_pokemon()
    random.shuffle(pokemon_database)

    print("\nChoose your Pokémon:")
    for i, p in enumerate(pokemon_database[:10]):
        print(f"{i + 1}. {p.name} (Types: {', '.join(p.types)})")

    while True:
        try:
            choice = int(input("Enter Pokémon number: ")) - 1
            if 0 <= choice < len(pokemon_database[:10]):
                player_pokemon = pokemon_database[choice]
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a number.")

    compatible = available_moves(move_database, player_pokemon.types)
    move_count = random.randint(4, 6)
    player_pokemon.moves = random.sample(compatible, k=min(move_count, len(compatible)))

    print(f"\nYou chose {player_pokemon.name} with the following moves:")
    for m in player_pokemon.moves:
        print(f"- {m.name} (Type: {m.type}, Power: {m.power}, Accuracy: {m.accuracy}%)")

    while battle(player_pokemon):
        regen = player_pokemon.regenerate()
        print(f"\n{player_pokemon.name} regains {round(regen, 1)} HP. (Current HP: {round(player_pokemon.hp, 1)})")


if __name__ == "__main__":
    main()
