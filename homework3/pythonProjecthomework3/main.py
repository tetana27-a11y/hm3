class Pet:
    def __init__(self):
        self.hunger = 50
        self.energy = 50

    def act(self):
        if self.hunger > 70:
            print("Їсть")
            self.hunger -= 20
        elif self.energy < 30:
            print("Спить")
            self.energy += 20
        else:
            print("Грається")
            self.hunger += 10
            self.energy -= 10

        self.hunger += 5
        self.energy -= 5

    def alive(self):
        return self.hunger < 100 and self.energy > 0


pet = Pet()

for i in range(10):
    print(f"\nДень {i+1}: голод={pet.hunger}, енергія={pet.energy}")
    if not pet.alive():
        print("❌ Кінець")
        break
    pet.act()
