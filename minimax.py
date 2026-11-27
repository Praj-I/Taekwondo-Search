from enum import Enum
from random import random

# requires python 3.12 or newer!
class Player(Enum):
    MAX = 1
    MIN = -1
    
    def transition(self):
        return Player(self.value * -1)

class GameState(Enum):
    ATTACK = 1
    DEFEND = 2
    
    def transition(self):
        if self.value == len(GameState):
            return GameState(1)
        return GameState(self.value + 1)

default_attacks = {"Straight Punch":1, "Roundhouse Kick":2, "Axe Kick":3, "Back Kick":4, "Spinning Hook Kick":5}
default_defends = {"Low Block":1, "Inner Block":2, "High Block":3, "Knifehand Block":4, "Slide Back":5}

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
        # moves (set each attack/defend to a random [0, 1) accuracy)
        self.attacks = {atk: [attacks[atk], random()] for atk in attacks}
        self.defends = {df: [defends[df], random()] for df in defends}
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
        # randomize accuracies
        for a in self.attacks:
            # points, accuracy
            self.attacks[a][1] = random()
        for d in self.defends:
            self.defends[d][1] = random()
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
            return 0                  # draw
        return winners[0].value       # MAX = +1, MIN = -1
    
    def evaluate(self) -> float:
        # estimate of MAX's utility, kept strictly inside (-1, 1)
        winDiff = self.wins[Player.MAX] - self.wins[Player.MIN]
        scoreDiff = (self.curScores[Player.MAX] - self.curScores[Player.MIN]) / self.goal
        return (winDiff + 0.5 * scoreDiff) / (self.rounds + 1)

# TODO
# minimax for taekwondo
def minimax(self, state: Taekwondo):
    def maxNode(self, s: Taekwondo):
        pass
            
    def minNode(self, s: Taekwondo):
        pass

    # all exps will be either (x points * accuracy), (0 points * (1 - accuracy))
    def expNode(self, s: Taekwondo):
        pass
        
    # terminal state
    winner = state.checkRoundWinner()
    if winner is not None:
        return winner.value
    # max
    if state.turn == Player.MAX:
        return maxNode(state)
    else:
        return minNode(state)
        
        
t = Taekwondo(10, 3)
nxt = t.tryMove("Roundhouse Kick")
print(t.turn)
print(t.curScores)
print(t.wins)
print("====")
print(nxt.turn)
print(nxt.curScores)
print(nxt.wins)