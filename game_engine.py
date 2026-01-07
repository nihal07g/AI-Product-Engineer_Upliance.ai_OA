import random
from typing import Tuple, Optional, Dict, List

class GameEngine:
    """
    Handles the game state and logic for 'Rock-Paper-Scissors-Plus'.
    
    Rules:
    - Best of 3 rounds (we play max 3 rounds).
    - Moves: rock, paper, scissors, bomb.
    - Bomb beats all, used once per game per player.
    - Bomb vs Bomb is a draw.
    """

    MOVES = ['rock', 'paper', 'scissors', 'bomb']

    def __init__(self):
        self.reset()

    def reset(self):
        """Resets the game state to the beginning."""
        self.round_number = 1
        self.max_rounds = 3
        self.user_score = 0
        self.bot_score = 0
        self.user_bomb_used = False
        self.bot_bomb_used = False
        self.game_over = False
        self.history: List[Dict] = []

    def get_state(self) -> Dict:
        """Returns the current game state summary."""
        return {
            "round": self.round_number,
            "user_score": self.user_score,
            "bot_score": self.bot_score,
            "game_over": self.game_over,
            "history_length": len(self.history)
        }

    def validate_move(self, move: str) -> Tuple[bool, str]:
        """
        Validates the user's move.
        Returns: (is_valid, error_message)
        """
        move = move.lower().strip()
        if move not in self.MOVES:
            return False, f"Invalid move '{move}'. Valid moves are: {', '.join(self.MOVES)}."
        
        if move == 'bomb' and self.user_bomb_used:
            return False, "You have already used your BOMB! Choose rock, paper, or scissors."
            
        return True, ""

    def _generate_bot_move(self) -> str:
        """Generates the bot's move, respecting the bomb rule."""
        choices = ['rock', 'paper', 'scissors']
        if not self.bot_bomb_used:
            # Low chance to use bomb to make it exciting, or random
            # Let's give it a 20% chance if available
            if random.random() < 0.2:
                return 'bomb'
        
        return random.choice(choices)

    def play_turn(self, user_move: str) -> Dict:
        """
        Executes a single turn of the game.
        Assumes user_move is already validated.
        """
        if self.game_over:
            return {"error": "Game is already over."}

        user_move = user_move.lower().strip()
        bot_move = self._generate_bot_move()

        # Update bomb usage flags immediately
        if user_move == 'bomb':
            self.user_bomb_used = True
        if bot_move == 'bomb':
            self.bot_bomb_used = True

        winner, reason = self._resolve_winner(user_move, bot_move)

        # Update scores
        if winner == 'user':
            self.user_score += 1
        elif winner == 'bot':
            self.bot_score += 1
        
        round_result = {
            "round": self.round_number,
            "user_move": user_move,
            "bot_move": bot_move,
            "winner": winner,
            "reason": reason,
            "user_score": self.user_score,
            "bot_score": self.bot_score
        }
        self.history.append(round_result)

        # Advance round or check game over
        self.round_number += 1
        if self.round_number > self.max_rounds:
            self.game_over = True
        
        # Check for early win condition (best of 3 means first to 2?)
        # Prompt says "After 3 rounds, the game must end". 
        # But if scores are 2-0, round 3 is pointless unless for checking bomb usage or fun.
        # Let's stick to playing all 3 rounds as per strict reading "After 3 rounds...".

        return round_result

    def _resolve_winner(self, u: str, b: str) -> Tuple[str, str]:
        """
        Determines the winner of the round.
        Returns: ('user'|'bot'|'draw', explanation)
        """
        if u == b:
            return 'draw', f"Both chose {u}. It's a draw!"
        
        # Bomb interactions
        if u == 'bomb':
            return 'user', "BOMB blasts everything! User wins the round."
        if b == 'bomb':
            return 'bot', "Bot used BOMB! It blasts your move. Bot wins the round."

        # Standard RPS
        wins = {
            'rock': 'scissors',
            'paper': 'rock',
            'scissors': 'paper'
        }
        
        if wins[u] == b:
            return 'user', f"{u.title()} beats {b}. User wins!"
        else:
            return 'bot', f"{b.title()} beats {u}. Bot wins!"
