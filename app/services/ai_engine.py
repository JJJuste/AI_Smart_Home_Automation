import random

class AIEngine:
    def suggest_action(self, device_name: str):
        actions = ["turn_on", "turn_off", "dim", "brighten"]
        return random.choice(actions)
