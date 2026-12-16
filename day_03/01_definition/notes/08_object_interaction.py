class Fighter:
    def __init__(self, health=100, defense=10):
        self.health = health
        self.defense = defense

    def attack(self, other):
        damage = 20 - other.defense
        other.health -= damage


player = Fighter()
enemy = Fighter(defense=5)

player.attack(enemy)
print(enemy.health)
print(player.health)
