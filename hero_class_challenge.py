class hero():
    allowed_types = ["mage", "warrior", "monk", "ninja"]

    def __init__(self, name: str, age: int, type: str):
        self.name = name.capitalize()
        self.age = age
        self.type = type.lower()


    def attack(self):
        if self.type not in self.allowed_types:
            raise ValueError(f"The {self.type} is not available yet, try another one!")

        if self.type == "mage":
            return f"The {self.type}, {self.name}, attacked using magic!"
        elif self.type == "warrior":
            return f"The {self.type}, {self.name}, attacked using sword!"
        elif self.type == "monk":
            return f"The {self.type}, {self.name}, attacked using martial arts!"
        else:
            return f"The {self.type}, {self.name}, attacked using shuriken!"
    
nala = hero("Nala", 45, "warrior")


