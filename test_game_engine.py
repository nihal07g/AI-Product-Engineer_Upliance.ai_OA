import unittest
from game_engine import GameEngine

class TestGameEngine(unittest.TestCase):
    def setUp(self):
        self.game = GameEngine()

    def test_initial_state(self):
        state = self.game.get_state()
        self.assertEqual(state['round'], 1)
        self.assertEqual(state['user_score'], 0)
        self.assertEqual(state['bot_score'], 0)
        self.assertFalse(self.game.user_bomb_used)

    def test_validate_move(self):
        valid, msg = self.game.validate_move('rock')
        self.assertTrue(valid)
        
        valid, msg = self.game.validate_move('banana')
        self.assertFalse(valid)
        self.assertIn("Invalid move", msg)

    def test_bomb_usage_limit(self):
        # First bomb should be valid
        valid, msg = self.game.validate_move('bomb')
        self.assertTrue(valid)
        
        # Play the turn with bomb
        self.game.play_turn('bomb')
        self.assertTrue(self.game.user_bomb_used)
        
        # Second bomb should be invalid
        valid, msg = self.game.validate_move('bomb')
        self.assertFalse(valid)
        self.assertIn("already used", msg)

    def test_rounds_progression(self):
        self.game.play_turn('rock')
        self.assertEqual(self.game.round_number, 2)
        
        self.game.play_turn('rock')
        self.assertEqual(self.game.round_number, 3)
        
        self.game.play_turn('rock')
        self.assertTrue(self.game.game_over)
        self.assertGreater(self.game.round_number, 3)

    def test_win_logic(self):
        # Force bot move by mocking _generate_bot_move or logic
        # Here we test specific resolution logic directly if possible,
        # but _resolve_winner is internal. We can test via public method 
        # but outcome is random. 
        # Let's test _resolve_winner directly since Python allows access to "private" methods
        
        # Rock beats Scissors
        winner, reason = self.game._resolve_winner('rock', 'scissors')
        self.assertEqual(winner, 'user')
        
        # Paper beats Rock
        winner, reason = self.game._resolve_winner('paper', 'rock')
        self.assertEqual(winner, 'user')
        
        # Bomb beats everything
        winner, reason = self.game._resolve_winner('bomb', 'rock')
        self.assertEqual(winner, 'user')
        winner, reason = self.game._resolve_winner('rock', 'bomb')
        self.assertEqual(winner, 'bot')
        
        # Bomb vs Bomb
        winner, reason = self.game._resolve_winner('bomb', 'bomb')
        self.assertEqual(winner, 'draw')

if __name__ == '__main__':
    unittest.main()
