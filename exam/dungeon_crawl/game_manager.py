from typing import List, Optional


class DungeonCrawlException(Exception):
    pass


class DungeonCrawlGame:

    def __init__(self):
        self._effect_and_actions = {}
        self._cards = {}
        self._ruoli = {}

    # R1
    def add_effect(self, effect_name: str, description: str, symbol: str) -> None:
        self._effect_and_actions[effect_name] = Effect(effect_name,description,symbol)

    def add_action(self, action_name: str, description: str) -> None:
        self._effect_and_actions[action_name] = Action(action_name,description)

    def get_action_or_effect(self, name: str) -> str:
        if name in self._effect_and_actions:
            return self._effect_and_actions[name].attacco()
        else:
            raise DungeonCrawlException
            
    # R2
    def add_card(self, card_name: str, level: int) -> None:
        self._cards[card_name]=Card(card_name,level)

    def add_effect_to_card(self, card_name: str, effect_name: str) -> None:
        self._cards[card_name].add_effect(effect_name)

    def add_action_to_card(self, card_name: str, action_name: str, value: int, action_range: int) -> None:
        self._cards[card_name].add_action(action_name,value,action_range)

    def get_card_effects(self, card_name: str) -> List[str]:
        return self._cards[card_name].get_effect()

    def get_card_actions(self, card_name: str) -> List[str]:
        return self._cards[card_name].get_action()

    # R3
    def add_role(self, role_name: str, num_card: int) -> None:
        self._ruoli[role_name] = Role(role_name,num_card)

    def add_card_to_role(self, role_name: str, card_name: str) -> None:
        if role_name not in self._ruoli or card_name not in self._cards:
            raise DungeonCrawlException
        
        card = self._cards[card_name] #prendo oggetto card
        self._ruoli[role_name].add_card(card) #aggiungo oggeto al ruolo

    def get_role_cards(self, role_name: str, max_level: Optional[int] = None) -> List[str]:
        return self._ruoli[role_name].get_card(max_level)
        

    # R5
    def add_character(self, character_name: str, role_name: str, level: int) -> None:
        pass

    def play_cards(self, character_name: str, card_1_name: str, card_2_name: str) -> None:
        pass

class Role:
    def __init__(self,role_name,num_card):
        self._role_name = role_name
        self._num_card = num_card
        self._cards = []

    def get_role_name(self):
        return self._role_name
    def get_num_card(self):
        return self._num_card
    
    def add_card(self,card):
        self._cards.append(card)

    def get_card(self,max_level = None):
        result = []
        for card in self._cards: #ciclo su ogni oggetto card
            if max_level is None or card.get_level() <= max_level:
                result.append(card.get_card_name()) #aggiungo nome carta alla lista 
        return result
            

class Effect:
    def __init__(self,name,description,symbol):
        self._name = name
        self._description = description
        self._symbol = symbol

    def get_name(self):
        return self._name
    def get_description(self):
        return self._description
    def get_symbol(self):
        return self._symbol
    
    def attacco(self):
        return f"{self._symbol}: {self._description}"

class Action:

    def __init__(self,action_name,description):
        self._action_name = action_name
        self._description = description

    def get_action_name(self):
        return self._action_name
    def get_description(self):
        return self._description
    
    def attacco(self):
        return f"{self._action_name}: {self._description}"
    
class Card:
    def __init__(self,card_name,level):

        self._card_name = card_name
        self._level = level
        self._effect = []
        self._action = []
    
    def get_card_name(self):
        return self._card_name
    def get_level(self):
        return self._level
    
    def add_effect(self,effect):
        self._effect.append(effect)
    def get_effect(self):
        return self._effect
    
    def add_action(self,action,value,action_range):
        azione = action + "," + str(value) + ","+ str(action_range)
        self._action.append(azione)
    def get_action(self):
        return self._action