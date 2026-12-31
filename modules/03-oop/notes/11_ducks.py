class FatDuck:
    def swim(self):
        print("Paddling slowly")

    def quack(self):
        print("QUACK")


class ThinDuck:
    def swim(self):
        print("Gliding")

    def quack(self):
        print("quack")


class LeaderDuck:
    def swim(self):
        print("Swimming in front")

    def quack(self):
        print("Quack! Follow me!")


ducks = [FatDuck(), ThinDuck(), LeaderDuck()]

for duck in ducks:
    duck.quack()
