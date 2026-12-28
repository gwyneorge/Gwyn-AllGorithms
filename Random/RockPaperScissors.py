def rock_paper_scissors(player1, player2):
    moves = ("rock", "paper", "scissors")
    if player1.lower() not in moves or player2.lower() not in moves:
        return "invalid move"
    match (player1.lower(), player2.lower()):
        case _ if player1 == player2:
            return "Tie"
        case ("rock", "scissors") | ("paper", "rock") | ("scissors", "paper"):
            return "Player 1 wins"
        case _:
            return "Player 2 wins"

print(rock_paper_scissors("Rock", "Rock"))
# should return "Tie".
print(rock_paper_scissors("Rock", "Paper"))
# should return "Player 2 wins".
print(rock_paper_scissors("Scissors", "Paper"))
# should return "Player 1 wins".
print(rock_paper_scissors("Rock", "Scissors"))
# should return "Player 1 wins".
print(rock_paper_scissors("Scissors", "Scissors"))
# should return "Tie".
print(rock_paper_scissors("Scissors", "Rock"))
# should return "Player 2 wins".