import os
import sys
import logging
from game_engine import GameEngine

# Suppress noisy logs
logging.basicConfig(level=logging.ERROR)

def main():
    # 1. Config
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY is missing.")
        print("Please set it in your environment variables.")
        return
    
    try:
        from google.adk import Agent, Runner
        from google.adk.sessions import InMemorySessionService
    except ImportError:
        print("Error: 'google-adk' library not found. Did you run 'pip install google-adk'?")
        return

    # 2. Setup Tools
    game = GameEngine()

    def start_game() -> str:
        """Resets the game and returns the rules."""
        game.reset()
        return (
            "Let's play Rock-Paper-Scissors-Plus!\n"
            "Rules:\n"
            "- Best of 3 rounds.\n"
            "- Standard moves: Rock, Paper, Scissors.\n"
            "- Special move: Bomb (beats everything, but only usable once per game).\n"
            "- Bomb vs Bomb is a Draw.\n"
            "Ready? What's your first move?"
        )

    def play_turn(move: str) -> dict:
        """Processes a player's move and returns the result."""
        is_valid, msg = game.validate_move(move)
        if not is_valid:
            return {"valid": False, "message": msg}
        
        return game.play_turn(move)

    def get_game_state() -> dict:
        return game.get_state()

    # 3. Agent
    instructions = (
        "You are a friendly Game Referee for Rock-Paper-Scissors-Plus. "
        "Keep the game flowing smoothly. "
        "When the user makes a move, use the 'play_turn' tool to see who won. "
        "Explain the round result clearly based on the tool output. "
        "If the game is over, announce the winner enthusiastically."
    )

    try:
        # Initialize the ADK agent
        referee = Agent(
            name="Referee",
            model="gemini-pro",
            instruction=instructions,
            tools=[start_game, play_turn, get_game_state]
        )
        
        # Initialize Session Service & Runner
        session_obj = InMemorySessionService()
        runner = Runner(
            agent=referee,
            session_service=session_obj,
            app_name="RefereeApp"
        )
        
    except Exception as e:
        print(f"Failed to start the Referee agent: {e}")
        return

    # 4. Loop
    print("\n--- Rock-Paper-Scissors-Plus (Type 'quit' to exit) ---")
    
    # We need a session ID for the runner
    session_id = "game_session_001"
    
    # Send an initial empty message or prompt to kickstart if needed, 
    # but the user usually speaks first.
    # We can print the rules manually as 'Bot' for UX.
    print("\nReferee: " + start_game()) 

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if not user_input:
                continue

            # Get response from the runner
            # Runner.run() requires keyword arguments: new_message, session_id, user_id
            response = runner.run(
                new_message=user_input, 
                session_id=session_id,
                user_id="user_01"
            )
            
            # Handle response output
            output_text = response.text if hasattr(response, 'text') else str(response)
            print(f"Referee: {output_text}")

            if game.game_over:
                print("\n--- Match Ended ---")
                final = game.get_state()
                if final['user_score'] > final['bot_score']:
                    print("Result: You Won!")
                elif final['bot_score'] > final['user_score']:
                    print("Result: Bot Won.")
                else:
                    print("Result: Match Draw.")
                break

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Something went wrong: {e}")
            logging.error(e, exc_info=True)
            break

if __name__ == "__main__":
    main()
