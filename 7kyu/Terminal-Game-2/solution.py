class Hero(object):
    def __init__(self, name='Hero', position='00', health=100,
                 damage=5, experience=0):
        self.name = name
        self.position = position
        self.health = health
        self.damage = damage
        self.experience = experience

    def move(self, direction):
        deltas = {
            "up": (-1, 0),
            "down": (1, 0),
            "left": (0, -1),
            "right": (0, 1),
        }
        row = int(self.position[0])
        col = int(self.position[1])
        d_row, d_col = deltas[direction]
        new_row = row + d_row
        new_col = col + d_col
        if not 0 <= new_row <= 4 or not 0 <= new_col <= 4:
            raise ValueError("Invalid direction")
        self.position = f"{new_row}{new_col}"



hero = Hero()
print(hero.position)
hero.move('down')
print(hero.position)
hero.move('down')
print(hero.position)
hero.move('right')
print(hero.position)
hero.move('right')
print(hero.position)
