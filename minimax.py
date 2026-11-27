from enum import Enum
from random import random

class Player(Enum):
    A = 1
    B = 2
    
    def transition(self):
        if self.value == len(Player):
            return Player(1)
        return Player(self.value + 1)

class GameState(Enum):
    ATTACK = 1
    DEFEND = 2
    
    def transition(self):
        if self.value == len(GameState):
            return GameState(1)
        return GameState(self.value + 1)

class Taekwondo:
    def __init__(self, attacks: dict, defends: dict, goal: int, roundsToWin: int):
        if len(attacks) < 1 or len(defends) < 1:
            raise ValueError("Must have >= 1 attack and >= 1 defend")
        if goal < 1:
            raise ValueError("Goal score must be >= 1")
        # current round
        self.round = 0
        self.roundsToWin = roundsToWin
        # moves (set each attack/defend to a random [0, 1) accuracy)
        self.attacks = {atk: [attacks[atk], random()] for atk in attacks}
        self.defends = {df: [defends[df], random()] for df in defends}
        # first to goal wins the round
        self.goal = goal
        # wins
        self.wins = {x:0 for x in Player}
        self.newRound()
    
    # starts a new round
    def newRound(self):
        if self.round == self.roundsToWin:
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
        self.turn = Player(self.round % len(Player))
        # always start with attacking
        self.state = GameState(1)
    
    # performs the given move
    def move(self, move: str):
        moves = self.attacks if self.state == GameState.ATTACK else self.defends
        if move not in moves:
            raise ValueError(f"Invalid Move for {"Attacking" if self.state == GameState.ATTACK else "Defending"}")
        # adds the points if the move is successful
        points, prob = self.attacks[move] if self.state == GameState.ATTACK else self.defends[move]
        if random() <= prob:
            print(f"{move} successful! +{points} points for {self.turn}! (Accuracy was {prob:.4f})")
            self.curScores[self.turn] += points
        else:
            print(f"{move} failed! No points awarded for {self.turn}! (Accuracy was {prob:.4f})")
        # will transition to next round if over
        if not self.checkRoundOver():
            # next turn/player
            self.turn = self.turn.transition()
            self.state = self.state.transition()
    
    # checks if a round is over
    def checkRoundOver(self):
        for player in self.curScores:
            if self.curScores[player] >= self.goal:
                self.wins[player] += 1
                self.round += 1
                print(f"{player} won this round! Score: {self.curScores[player]}")
                # check for game over, otherwise new round
                if not self.checkGameOver(player):
                    self.newRound()
                return True
        return False
    
    # checks if the game is over
    def checkGameOver(self, player):
        if self.wins[player] >= self.roundsToWin:
            print(f"Game Over: {player} wins!")
            return True
        return False
        

# TODO
# minimax for taekwondo
class MiniMax:
    def __init__(self):
        pass
    
    def minimax(self, state: Taekwondo):
        pass
    
    def maxNode(self, state: Taekwondo):
        pass

    def minNode(self, state: Taekwondo):
        pass

    def expNode(self, state: Taekwondo):
        pass

attacks = {"Straight Punch":1, "Roundhouse Kick":2, "Axe Kick":3, "Back Kick":4, "Spinning Hook Kick":5}
defends = {"Low Block":1, "Inner Block":2, "High Block":3, "Knifehand Block":4, "Slide Back":5}

t = Taekwondo(attacks, defends, 10, 3)
t.move("Roundhouse Kick")
t.move("Low Block")
print(t.turn)
print(t.curScores)
print(t.wins)
t.move("Straight Punch")
t.move("Slide Back")
print(t.turn)
print(t.curScores)
print(t.wins)