# Rock-Paper-Scissors-Plus (AI Game Referee)

Submission for upliance.ai - AI Product Engineer (Conversational Agents) assignment.

This project implements a minimal AI Game Referee that conducts a game of Rock-Paper-Scissors-Plus. It uses the Google Agent Development Kit (ADK) to handle the conversational interface while maintaining strict game logic in a deterministic engine.

## Project Structure

- `main.py`: Entry point. Configures the ADK Agent and Runner, and handles the CLI loop.
- `game_engine.py`: Core game logic class. Handles validation, state tracking, and resolving rounds.
- `test_game_engine.py`: Unit tests for the game logic.

## Architecture

The solution uses a **Tools-Use** pattern:
1.  **Agent (Referee)**: Powered by Gemini Pro via Google ADK. Its role is strictly to understand user intent (e.g., "I choose rock") and call the appropriate tool.
2.  **Tools (Engine)**: The actual game rules and state live here.
    - `play_turn(move)`: Validates the move, generates the bot's counter-move, and returns the result.
    - `start_game()`: Resets the state for a new match.
    - `get_game_state()`: Provides current scores.

This ensures the game rules are enforced by code, not by the LLM (preventing hallucinations).

## Instructions

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Set API Key**:
    ```powershell
    # PowerShell
    $env:GOOGLE_API_KEY="your_api_key_here"
    ```
    *(Or `set GOOGLE_API_KEY=...` in CMD)*
3.  **Run**:
    ```bash
    python main.py
    ```

## Design Choices

-   **State Management**: Game state is held in memory (`InMemorySessionService` for conversation, `GameEngine` class for game rules).
-   **ADK Runner**: Used the `Runner` class to execute the agent, which handles the session context automatically.
-   **Bomb Logic**: The "Bomb" move is tracked via a boolean flag in the engine. Attempting to use it twice returns a strict validation error.
