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
    
    # returns a copy of self
    def copy(self):
        res = Taekwondo()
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
    
    # performs the given move; returns the resulting game
    def move(self, move: str):
        game = self.copy()
        if game.checkGameWinner() is not None:
            return game
        moves = game.attacks if game.state == GameState.ATTACK else game.defends
        if move not in moves:
            raise ValueError(f"Invalid Move for {"Attacking" if game.state == GameState.ATTACK else "Defending"}")
        # adds the points if the move is successful
        points, prob = game.attacks[move] if game.state == GameState.ATTACK else game.defends[move]
        if random() < prob:
            print(f"{move} successful! +{points} points for {game.turn}! (Accuracy was {prob:.4f})")
            game.curScores[game.turn] += points
        else:
            print(f"{move} failed! No points awarded for {game.turn}! (Accuracy was {prob:.4f})")
            
        roundWinner = game.checkRoundWinner()
        if roundWinner is None:
            # next turn/player (only change player if switching from Attack -> Defend due to ABBA pattern of playing)
            if game.state == GameState.ATTACK:
                game.turn = game.turn.transition()
            game.state = game.state.transition()
        # check for game over, otherwise new round
        else:
            game.wins[roundWinner] += 1
            print(f"{roundWinner} won this round! Score: {game.curScores[roundWinner]}")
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
nxt = t.move("Roundhouse Kick")
print(t.turn)
print(t.curScores)
print(t.wins)
print("====")
print(nxt.turn)
print(nxt.curScores)
print(nxt.wins)