from item import base as item
from item.base import item_lib as item_lib


class Class:
    def __init__(self,):
        pass

class Character:
    def __init__(self, name, Class, race, background):
        self.name = name
        self.race = race
        self.background = background
        
        self.inventory = {}
        self.inventory["cion"] = item.Item("cion", "cion", cion = item.cion(0))
        self.stat_block = {
            "Strength": 0, "Dexterity": 0, "Constitution": 0,
            "Intelligence": 0, "Wisdom": 0, "Charisma": 0
            }
       
        self.stats = {
            "Acrobatics": 0, "Animal Handling": 0, "Arcana": 0,
            "Athletics": 0, "Deception": 0, "History": 0,
            "Insight": 0, "Intimidation": 0, "Investigation": 0,
            "Medicine": 0, "Nature": 0, "Perception": 0,
            "Performance": 0, "Persuasion": 0, "Religion": 0,
            "Sleight of Hand": 0, "Stealth": 0, "Survival": 0 
        }
        
        self.combat_stats = {
            "max_health": 100, "current_health": 100, "temprary_health": 0,
            "armor_class": 10, "initiative": 0, 
        }

        def add_item(self, item):
            if item.name in self.inventory:
                self.inventory[item.name].quontity += 1
            elif item.name in item_lib["lib"]:
                self.inventory[item.name].append(item)





