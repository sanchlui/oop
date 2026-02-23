
class Hero:
    def __init__(self, name, health, attack):
        self.Kael = name
        self.Health = health
        self.attack = attack
        self.is_alive = True


hero = Hero("Kael", 120, 300)
print(hero.Kael)



class Monster:
    def __init__(self, name, monster_type, max_health):
        self.name = name
        self.monster_type = monster_type
        self.max_health = max_health

        goblin = Monster("Kevin", "Goblin", 60)

