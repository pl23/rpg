class Wepon:
    def __init__(self, data):
        self.effect = data[0]
        self.damage = data[1]
    def use(self, target):
        target.health -= self.damage
    
class Equip:
    def __init__(self, data = []):
        self.effect = data[0]
        self.defense = data[1]


class Key_item:
    def __init__(self, data = []):
        self.data = data[0]

class Cion:
    def __init__(self, quontity):
        self.quontity = quontity

    def add(self, amount):
        self.quontity += amount
    
    def remove(self, amount):
        if amount > self.quontity:
            raise ValueError("Not enough cions")
        self.quontity -= amount

    def set (self, amount, dev = False):
        if dev != False:
            self.quontity = amount
        else:
            raise ValueError("You can only set cions in dev mode")
            


class helling:
    def __init__(self, amount):
        self.amount = amount

    def use(self, target):
        target.health += self.amount

class aoe:
    def __init__(self, data = []):
        Range_distance = data[0]
        Range_type = data[1]

    def use(self,):
        for target in self.Range_distance:
            pass #to do






class Consumable:
    def __init__(self, type, data = []):
        self.type = type
        if type == "helling":
            self.helling = helling(data[0])
        else:
            raise ValueError("Invalid consumable type")







class Item:
    def __init__(self, name, type, weapon = [], equip = [], consumable = [], key_item = [], cion = []):
        self.name = name
        self.type = type
        if type == "weapon":
            self.weapon = Wepon()
        elif type == "equip":
            self.equip = equip
        elif type == "consumable":
            self.consumable = consumable

        elif type == "key_item":
            self.key_item = key_item
        elif type == "cion":
            self.cion = cion    
        else:
            raise ValueError("Invalid item type")
        
