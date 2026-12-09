Group Members: Prajwala Immareddy, Alyssa Szeto

## Game Logic
1. Players will start the game by agreeing upon a set of attack and defend moves (each worth an agreed upon number of points), a number of points to win a round, and the number of rounds to play (whoever wins the most rounds wins).
2. Each round will consist of players taking turns in the following phases: Player 1 Attack, Player 2 Defend, Player 2 Attack, Player 1 Defend, and so on until the winning number of points is reached.
3. Attacks and Defends will have consistent accuracies each round, with consistent point values as stated in rule 1. In a given round, a player will choose a move, and if the move is successful, will earn those number of points (no points are awarded for missed moves).
4. Currently, a round will end as soon as a player reaches the points threshold (ex: if Player 1 Attacks first and reaches the winning number of points, Player 2 will not get to defend).

## Minimax Logic
1. Check who's turn it is, the game state they're in (attack/defend), and call the appropriate max/min functions.
2. Accuracies are determined by a table where more powerful (i.e. worth more points) attacks are less likely to succeed, starting at a 0.1 failure rate and capped at a 0.7 failure rate.
3. EXP nodes return (probability of succeeding + probability of failing). Each agent picks the best move based on highest expected value (i.e. maximize points while being realistic about what will succeed).
(minimax → max/minNode → expNode → minimax)

## AI Logic
This game represents an expectiminimax search problem. Player 1 will be a MAX and Player 2 will be a MIN nodes respectively. MAX will choose between the attack moves, with each move being an EXP node between the value of the move (probability is random for each round) and 0 (if a miss occurs). Then MIN will do the same with the defends, with each block having a probability. Then, they swap.

## Design Philosophy
We attempted to make most classes in our game scalable and fairly abstract to allow for fluid development, with the exception of the Player Enum, as we needed specifically two discrete classes for minimax search at this time.