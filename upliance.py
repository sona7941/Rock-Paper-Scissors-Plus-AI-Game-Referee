import random
# Google ADK Import (with fallback)
try:
    from google.adk import Agent, tool
except ImportError:
    # Fallback so the code can run locally without Google ADK
    def tool(func):
        return func

    class Agent:
        def __init__(self, name, tools):
            self.name = name
            self.tools = tools

# Constants
ALLOWED_MOVES = ["rock", "paper", "scissors", "bomb"]

# Game State Initialization
def create_initial_game_state():
    return {

        "current_round": 1,
        "user_score": 0,
        "bot_score": 0,
        "has_user_used_bomb": False,
        "has_bot_used_bomb": False,
        "is_game_over": False
    }


# TOOLS (Logic + State Handling — NO I/O)

@tool
def validate_player_move(player_input: str, game_state: dict) -> dict:
    normalized_move = player_input.lower().strip()

    if normalized_move not in ALLOWED_MOVES:
        return {"is_valid": False, "error": "Invalid move"}

    if normalized_move == "bomb" and game_state["has_user_used_bomb"]:
        return {"is_valid": False, "error": "Bomb already used"}

    return {"is_valid": True, "move": normalized_move}


@tool
def determine_round_winner(player_move: str, bot_move: str) -> str:
    if player_move == bot_move:
        return "draw"

    if player_move == "bomb":
        return "user"

    if bot_move == "bomb":
        return "bot"

    if player_move == "rock" and bot_move == "scissors":
        return "user"
    if player_move == "scissors" and bot_move == "paper":
        return "user"
    if player_move == "paper" and bot_move == "rock":
        return "user"

    return "bot"


@tool
def apply_round_result_to_state(
    game_state: dict,
    round_winner: str,
    player_move: str,
    bot_move: str
) -> dict:
    if round_winner == "user":
        game_state["user_score"] += 1
    elif round_winner == "bot":
        game_state["bot_score"] += 1

    if player_move == "bomb":
        game_state["has_user_used_bomb"] = True
    if bot_move == "bomb":
        game_state["has_bot_used_bomb"] = True

    game_state["current_round"] += 1

    if game_state["current_round"] > 3:
        game_state["is_game_over"] = True

    return game_state


# Helper (Non-tool)
def choose_bot_move(game_state: dict) -> str:
    available_moves = ["rock", "paper", "scissors"]

    if not game_state["has_bot_used_bomb"]:
        available_moves.append("bomb")

    return random.choice(available_moves)

# Agent Setup
referee_agent = Agent(
    name="RockPaperScissorsPlusReferee",
    tools=[
        validate_player_move,
        determine_round_winner,
        apply_round_result_to_state
    ]
)

# Game Driver (CLI Loop)
def start_game():
    game_state = create_initial_game_state()

    print("Welcome to Rock–Paper–Scissors–Plus!")
    print("Best of 3 rounds")
    print("Valid moves: rock, paper, scissors, bomb")
    print("Bomb can be used once. Invalid input wastes the round.")

    while not game_state["is_game_over"]:
        print(f"\nRound {game_state['current_round']}")
        player_input = input("Enter your move: ")

        # ---- Validate player input
        validation_result = validate_player_move(player_input, game_state)

        if not validation_result["is_valid"]:
            print(validation_result["error"])
            game_state["current_round"] += 1

            if game_state["current_round"] > 3:
                game_state["is_game_over"] = True
            continue

        player_move = validation_result["move"]
        bot_move = choose_bot_move(game_state)

        # ---- Determine winner
        round_winner = determine_round_winner(player_move, bot_move)

        print(f"You played: {player_move}")
        print(f"Bot played: {bot_move}")

        if round_winner == "draw":
            print("This round is a draw.")
        elif round_winner == "user":
            print("You win this round!")
        else:
            print("Bot wins this round.")

        # ---- Update game state
        game_state = apply_round_result_to_state(
            game_state,
            round_winner,
            player_move,
            bot_move
        )

    # Final Result
    print("\nGame Over!")
    print(
        f"Final Score → You: {game_state['user_score']} | "
        f"Bot: {game_state['bot_score']}"
    )

    if game_state["user_score"] > game_state["bot_score"]:
        print("You win the game!")
    elif game_state["bot_score"] > game_state["user_score"]:
        print("Bot wins the game!")
    else:
        print("The game is a draw!")

# Entry Point
if __name__ == "__main__":
    start_game()
