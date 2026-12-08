from enum import Enum
from random import random

# requires python 3.12 or newer!
class Player(Enum):
    MAX = 1
    MIN = -1
    
    # Return the other player
    def transition(self):
        return Player(self.value * -1)

class GameState(Enum):
    ATTACK = 1
    DEFEND = 2
    
    # Choose if we're attacking or defending
    def transition(self):
        if self.value == len(GameState):
            return GameState(1)
        return GameState(self.value + 1)

default_attacks = {"Straight Punch": 1,
                    "Roundhouse Kick": 2,
                    "Axe Kick": 3,
                    "Back Kick": 4,
                    "Spinning Hook Kick": 5}
default_defends = {"Low Block": 1,
                    "Inner Block": 2,
                    "High Block": 3,
                    "Knifehand Block": 4,
                    "Slide Back": 5}
accuracy_table = {1: 0.90,
                2: 0.70,
                3: 0.55,
                4: 0.40,
                5: 0.30}

class Taekwondo:
    def __init__(self, goal=10, rounds=3, attacks=default_attacks, defends=default_defends):
        if len(attacks) < 1 or len(defends) < 1:
            raise ValueError("Must have >= 1 attack and >= 1 defend")
        if goal < 1:
            raise ValueError("Goal score must be >= 1")
        # first to goal wins the round
        self.goal = goal
        # current round
        self.round = 0
        self.rounds = rounds
        # moves (set each attack/defend to accuracy as defined earlier)
        self.attacks = {atk: [attacks[atk], accuracy_table[attacks[atk]]] for atk in attacks}
        self.defends = {df: [defends[df], accuracy_table[defends[df]]] for df in defends}
        # wins
        self.wins = {x:0 for x in Player}
        self.newRound()

    # returns a copy of self (non mutative)
    def copy(self):
        res = Taekwondo.__new__(Taekwondo)
        res.goal = self.goal
        res.round = self.round
        res.rounds = self.rounds
        res.attacks = {atk: [self.attacks[atk][0], self.attacks[atk][1]] for atk in self.attacks}
        res.defends = {df: [self.defends[df][0], self.defends[df][1]] for df in self.defends}
        res.wins = self.wins.copy()
        res.curScores = self.curScores.copy()
        res.turn = self.turn
        res.state = self.state
        
        return res
    
    # starts a new round
    def newRound(self) -> None:
        if self.round >= self.rounds:
            raise ValueError("Game is Over")
        self.round += 1
        # get accuracies
        for attack in self.attacks:
            self.attacks[attack][1] = accuracy_table[self.attacks[attack][0]]
        for defense in self.defends:
            self.defends[defense][1] = accuracy_table[self.defends[defense][0]]
        # current scores
        self.curScores = {x:0 for x in Player}
        # each new round starts with another different player
        self.turn = Player((-1) ** (self.round + 1))
        # always start with attacking
        self.state = GameState(1)
    
    # tries to performs the given move; returns the resulting game
    def tryMove(self, move: str):
        if self.isOver():
            return self.copy()
        moves = self.legalMoves()
        if move not in moves:
            raise ValueError(f"Invalid Move for {"Attacking" if self.state == GameState.ATTACK else "Defending"}")
        points, prob = self.moveInfo(move)
        hit = random() < prob
        print(f"{move} {"successful" if hit else "failed"}! +{points if hit else 0} points for {self.turn}! (Accuracy was {prob:.4f})")
        # perform move
        res = self.move(move if hit else None)
        # check for winner
        if sum(res.wins.values()) > sum(self.wins.values()):
            print(f"{self.turn} won this round! Score: {self.curScores[self.turn] + points}")
        return res
            
    # performs the given move; returns the resulting game
    def move(self, move: str | None):
        game = self.copy()
        if game.isOver():
            return game
        if move is not None:
            game.curScores[game.turn] += game.moveInfo(move)[0]
        roundWinner = game.checkRoundWinner()
        if roundWinner is None:
            # next turn/player (only change player if switching from Attack -> Defend due to ABBA pattern of playing)
            if game.state == GameState.ATTACK:
                game.turn = game.turn.transition()
            game.state = game.state.transition()
        # check for game over, otherwise new round
        else:
            game.wins[roundWinner] += 1
            if game.checkGameWinner() is None:
                game.newRound()
        return game
    
    # checks if a round is over
    def checkRoundWinner(self) -> Player | None:
        for player in self.curScores:
            if self.curScores[player] >= self.goal:
                return player
        return None
    
    # returns the Winner(s) if it exists, else None
    def checkGameWinner(self) -> list[Player] | None:
        # no winner until all rounds played
        if sum(self.wins.values()) != self.rounds:
            return None
        best = []
        for player in self.wins:
            if not best:
                best.append((player, self.wins[player]))
            elif self.wins[player] == best[0][1]:
                best.append((player, self.wins[player]))
            elif self.wins[player] > best[0][1]:
                best = [(player, self.wins[player])]
        return [x[0] for x in best]
    
    def legalMoves(self) -> list[str]:
        return list(self.attacks if self.state == GameState.ATTACK else self.defends)

    def moveInfo(self, move: str) -> tuple[int, float]:
        # (points, accuracy) of a move in the current phase
        points, prob = (self.attacks if self.state == GameState.ATTACK else self.defends)[move]
        return points, prob

    def isOver(self) -> bool:
        return self.checkGameWinner() is not None

    # search methods
    def utility(self) -> int:
        # only valid when isOver(); from MAX's perspective
        winners = self.checkGameWinner()
        if len(winners) > 1:
            return 0
        return winners[0].value
    
    def evaluate(self) -> float:
        # estimate of MAX's utility, kept strictly inside (-1, 1)
        winDiff = self.wins[Player.MAX] - self.wins[Player.MIN]
        scoreDiff = (self.curScores[Player.MAX] - self.curScores[Player.MIN]) / self.goal
        return (winDiff + 0.5 * scoreDiff) / (self.rounds + 1)

# Expectiminimax
class Expectiminimax:
    def minimax(self, state: Taekwondo, depth):
        # terminal state
        winner = state.checkRoundWinner()
        if winner is not None:
            return winner.value
        if depth <= 0:
            return state.evaluate()

        # Decide who's doing what based on game state, not turn
        moves = default_attacks if state.state == GameState.ATTACK else default_defends

        if state.turn == Player.MAX:
            return self.maxNode(state, moves, depth)
        else:
            return self.minNode(state, moves, depth)

    def maxNode(self, s: Taekwondo, attacks, d):
            best_attack = float('-inf')
            for attack, _ in attacks.items():
                chance_landing = self.expNode(s, attack, d-1)
                best_attack = max(best_attack, chance_landing)
            return best_attack

    def minNode(self, s: Taekwondo, defenses, d):
        best_defense = float('inf')
        for defense, _ in defenses.items():
            chance_landing = self.expNode(s, defense, d-1)
            best_defense = min(best_defense, chance_landing)
        return best_defense

    # Return expected value
    def expNode(self, s: Taekwondo, move, d):
        _, accuracy = s.moveInfo(move)
        # Move hits
        landed_state = s.move(move)
        # Move misses
        missed_state = s.move(None)

        # If move lands, add points and advance turn. If it misses, advance turn.
        return (accuracy * self.minimax(landed_state, d-1)) + ((1 - accuracy) * self.minimax(missed_state, d-1))
    
    # Return best move for agent to take
    def getBestMove(self, state, depth):
        moves = state.legalMoves()
        best_pt_value = float('-inf') if state.turn == Player.MAX else float('inf')
        best_move = None

        # For each move
        for move in moves:
            # Get expected value
            curr_value = self.expNode(state, move, depth - 1)

            # Update best attack/defense
            if state.turn == Player.MAX and curr_value > best_pt_value:
                best_pt_value = curr_value
                best_move = move
            elif state.turn == Player.MIN and curr_value < best_pt_value:
                best_pt_value = curr_value
                best_move = move

        return best_move

# Run game
max_win_count = 0
min_win_count = 0

def playGame(depth):
    global max_win_count, min_win_count
    agent = Expectiminimax()
    t = Taekwondo(10, 3)

    while not t.isOver():
        move = agent.getBestMove(t, depth)
        t = t.tryMove(move)

    print("Final wins:", t.wins)
    print("Game winner(s):", t.checkGameWinner())

    if (Player.MAX in t.checkGameWinner()):
        max_win_count += 1
    else:
        min_win_count += 1

for i in range(100):
    playGame(4)

print("MAX wins:", max_win_count)
print("MIN wins:", min_win_count)
