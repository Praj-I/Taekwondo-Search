from enum import Enum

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
    def __init__(self, attacks: dict, defends: dict, goal: int):
        if len(attacks) < 1 or len(defends) < 1:
            raise ValueError("Must have >= 1 attack and >= 1 defend")
        if goal < 1:
            raise ValueError("Goal score must be >= 1")
        
        # hashmaps of {Name: Points}
        self.attacks = attacks
        self.defends = defends
        # current round
        self.round = 0
        # first to goal wins
        self.goal = goal
        self.newRound()
    
    # starts a new round
    def newRound(self):
        self.round += 1
        self.curScores = {x:0 for x in Player}
        # each new round starts with another different player
        self.turn = Player(self.round % len(Player))
        # always start with attacking
        self.state = GameState(1)
    
    # performs the given move
    def move(self, move: str):
        moves = self.attacks if self.state == GameState.ATTACK else self.defends
        if move not in moves:
            raise ValueError("Invalid Move")
        # TODO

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
t = Taekwondo(attacks, defends, 10)