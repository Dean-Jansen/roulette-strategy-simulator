import random

class RouletteWheel:
    """
    Simulates a roulette wheel with configurable variants (European or American).
    European: 37 pockets (1-36, 0)
    American: 38 pockets (1-36, 0, 00)
    """
    
    def __init__(self, wheel_type="american"):
        """
        Initialize the roulette wheel with red, black, and green numbers.
        
        Args:
            wheel_type (str): 'american' or 'european'
        """
        self.wheel_type = wheel_type
        self.RED_NUMBERS = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
        self.BLACK_NUMBERS = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
        
        if wheel_type == "american":
            self.GREEN_NUMBERS = [0, 37]  # 37 represents 00
            self.total_pockets = 38
        else:  # european
            self.GREEN_NUMBERS = [0]
            self.total_pockets = 37

    def spin(self):
        """
        Simulate a single spin of the roulette wheel.
        
        Returns:
            str: 'red', 'black', or 'green' depending on the result.
        """
        if self.wheel_type == "american":
            result = random.randint(0, 37)  # 0 is 0, 37 is 00
        else:  # european
            result = random.randint(0, 36)
        
        if result in self.GREEN_NUMBERS:
            return "green"
        elif result in self.RED_NUMBERS:
            return "red"
        else:
            return "black"

    def get_win_probability(self, bet_type="red"):
        """
        Return the win probability for a given bet type.
        
        Args:
            bet_type (str): The type of bet ('red', 'black', or 'green').
        Returns:
            float: Probability of winning for the specified bet type.
        """
        if bet_type in ["red", "black"]:
            return 18 / self.total_pockets
        elif bet_type == "green":
            return len(self.GREEN_NUMBERS) / self.total_pockets
        return 0
    
    def get_house_edge(self):
        """
        Calculate the house edge for this wheel.
        
        Returns:
            float: House edge as a percentage (e.g., 0.027 for 2.7%)
        """
        return 1 - 2 * self.get_win_probability("red")