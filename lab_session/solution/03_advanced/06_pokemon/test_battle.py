import unittest
from importlib import import_module
from unittest.mock import patch

pokemon = import_module("pokemon")


class BattleTests(unittest.TestCase):
    def setUp(self):
        self.player, self.enemy = pokemon.load_pokemon()[:2]
        with patch.object(pokemon, "random_pokemon", return_value=self.enemy):
            self.fight = pokemon.Battle(self.player, pokemon.load_type_chart())
        output = patch("builtins.print")
        self.output = output.start()
        self.addCleanup(output.stop)

    def test_every_pokemon_has_enough_damaging_moves(self):
        moves = pokemon.load_moves()
        for creature in pokemon.load_pokemon():
            choices = pokemon.available_moves(moves, creature.types)
            self.assertGreaterEqual(len(choices), 6, creature.name)
            for move in choices:
                self.assertIn(move.type, creature.types)
                self.assertTrue(move.usable and move.power > 0 and move.accuracy > 0)

    def test_miss_spends_one_pp_and_ends_turn(self):
        move = pokemon.Move("Miss", "Normal", 40, 1, accuracy=0)
        self.player.moves = [move]
        with patch("builtins.input", side_effect=["1"]) as ask:
            self.fight.player_turn()
        ask.assert_called_once()
        self.assertEqual(move.pp, 0)
        self.assertEqual(self.enemy.hp, self.enemy.max_hp)
        self.output.assert_any_call(f"{self.player.name}'s move missed!")

    def test_empty_move_prompts_again_without_spending_a_turn(self):
        empty = pokemon.Move("Empty", "Normal", 40, 0)
        valid = pokemon.Move("Hit", "Normal", 40, 2)
        self.player.moves = [empty, valid]
        with patch("builtins.input", side_effect=["abc", "0", "1", "2"]):
            self.fight.player_turn()
        self.output.assert_any_call("That move has no more PP!")
        self.assertEqual((empty.pp, valid.pp), (0, 1))
        self.assertLess(self.enemy.hp, self.enemy.max_hp)

    def test_exhausted_or_immune_opponents_draw_before_prompting(self):
        self.player.types = ["Normal"]
        self.enemy.types = ["Ghost"]
        with patch.object(self.fight, "player_turn", side_effect=AssertionError):
            self.assertFalse(self.fight.run())
            self.player.moves = [pokemon.Move("Hit", "Normal", 40, 2)]
            self.enemy.moves = [pokemon.Move("Haunt", "Ghost", 40, 2)]
            self.assertFalse(self.fight.run())

    def test_one_exhausted_side_does_not_force_a_draw(self):
        self.player.hp = 1
        self.enemy.moves = [pokemon.Move("Hit", "Normal", 100, 1)]
        self.assertFalse(self.fight.run())
        self.assertTrue(self.player.knocked_out)

    def test_last_pp_miss_and_enemy_miss_end_in_a_draw(self):
        self.player.moves = [pokemon.Move("Hit", "Normal", 40, 1)]
        self.enemy.moves = [pokemon.Move("Hit", "Normal", 40, 1)]
        with patch.object(pokemon.Move, "hits", return_value=False), \
                patch("builtins.input", side_effect=["1"]):
            self.assertFalse(self.fight.run())
        for creature in (self.player, self.enemy):
            self.assertEqual(creature.moves[0].pp, 0)
            self.assertEqual(creature.hp, creature.max_hp)

    def test_knockout_wins_without_a_counterattack(self):
        self.player.moves = [pokemon.Move("Hit", "Normal", 40, 1)]
        self.enemy.hp = 1
        with patch("builtins.input", return_value="1"), \
                patch.object(self.fight, "enemy_turn") as counterattack:
            self.assertTrue(self.fight.run())
        counterattack.assert_not_called()

    def test_draw_ends_the_series_without_healing_or_a_rematch(self):
        with patch("builtins.input", return_value="1"), \
                patch.object(pokemon.Battle, "run", side_effect=[False]) as run, \
                patch.object(pokemon.Pokemon, "regenerate") as heal:
            pokemon.main()
        run.assert_called_once()
        heal.assert_not_called()


if __name__ == "__main__":
    unittest.main()
