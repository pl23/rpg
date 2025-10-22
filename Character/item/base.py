item_lib = {"lib":{"wood_sword":{"type":"weapon", "effect":"slash", "damage":10}}}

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

   
class Helling:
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
            self.helling = Helling(data[0])
        else:
            raise ValueError("Invalid consumable type")







class Item:
    def __init__(self, name, tpe, quontity , weapon = [], equip = [], consumable = [], key_item = [], cion = []):
        self.name = name
        self.type = type
        self.quontity = quontity
        if type == "weapon":
            self.weapon = Wepon()
        elif type == "equip":
            self.equip = Equip()
        elif type == "consumable":
            self.consumable = Consumable()

        elif type == "key_item":
            self.key_item = Key_item()
        elif type == "cion":
            self.cion = Cion()    
        else:
            raise ValueError("Invalid item type")
        
