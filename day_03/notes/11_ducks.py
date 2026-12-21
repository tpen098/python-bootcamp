class Duck:
    def swim(self):
        print("Paddling")

    def quack(self):
        print("Quack")


class RubberDuck:
    def swim(self):
        print("Floating")

    def quack(self):
        print("Squeak")


class DuckPerson:
    def swim(self):
        print("Doggy paddling")

    def quack(self):
        print("Quack, I guess")


ducks = [Duck(), RubberDuck(), DuckPerson()]

for duck in ducks:
    duck.quack()
