class BettingStrategy:
    """
    Base class for betting strategies.
    Provides interface for getting and updating bet amounts.
    """
    
    def __init__(self, base_bet):
        """
        Initialize the betting strategy.
        
        Args:
            base_bet (float): The base bet amount for the strategy.
        """
        self.base_bet = base_bet
        self.current_bet = base_bet
    
    def get_bet(self):
        """
        Return the current bet amount.
        
        Returns:
            float: The current bet amount.
        """
        return self.current_bet
    
    def update_bet(self, win):
        """
        Update the bet amount based on the outcome.
        
        Args:
            win (bool): True if the previous bet was a win, False otherwise.
        """
        pass

    def reset(self):
        """
        Reset any internal state for a new trial.
        """
        self.current_bet = self.base_bet

class Martingale(BettingStrategy):
    """
    Martingale strategy: Double bet after loss, reset to base bet after win.
    """
    
    def update_bet(self, win):
        """
        Update bet according to Martingale strategy.
        Double bet after loss, reset to base bet after win.
        """
        if win:
            self.current_bet = self.base_bet
        else:
            self.current_bet *= 2

class ConstantBet(BettingStrategy):
    """
    Constant Bet strategy: Always bet the same amount every spin.
    """
    
    def update_bet(self, win):
        """
        Always reset bet to base bet, regardless of outcome.
        """
        self.current_bet = self.base_bet

class Fibonacci(BettingStrategy):
    """
    Fibonacci strategy: Bet amount follows Fibonacci sequence, step back two on win, forward one on loss.
    """
    
    def __init__(self, base_bet):
        """
        Initialize the Fibonacci strategy.
        
        Args:
            base_bet (float): The base bet amount.
        """
        super().__init__(base_bet)
        self.sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        self.index = 0
    
    def get_bet(self):
        """
        Return the current bet amount based on the Fibonacci sequence.
        
        Returns:
            float: The current bet amount.
        """
        return self.base_bet * self.sequence[self.index]
    
    def update_bet(self, win):
        """
        Update bet index according to Fibonacci strategy.
        Step back two on win, forward one on loss.
        """
        if win:
            self.index = max(0, self.index - 2)
        else:
            self.index = min(self.index + 1, len(self.sequence) - 1)
    
    def reset(self):
        """Reset Fibonacci state."""
        self.index = 0
        self.current_bet = self.base_bet

class DAlembert(BettingStrategy):
    """
    D'Alembert strategy: Increase bet by 1 unit after loss, decrease by 1 unit after win.
    """
    
    def __init__(self, base_bet):
        """
        Initialize the D'Alembert strategy.
        
        Args:
            base_bet (float): The base bet amount.
        """
        super().__init__(base_bet)
        self.unit = base_bet
    
    def update_bet(self, win):
        """
        Update bet according to D'Alembert strategy.
        Increase by 1 unit after loss, decrease by 1 unit after win.
        """
        if win:
            self.current_bet = max(self.unit, self.current_bet - self.unit)
        else:
            self.current_bet += self.unit

class Labouchere(BettingStrategy):
    """
    Labouchère (Cancellation) strategy: Work through a sequence, betting the sum of first and last elements.
    """
    
    def __init__(self, base_bet):
        """
        Initialize the Labouchère strategy.
        
        Args:
            base_bet (float): The base bet amount.
        """
        super().__init__(base_bet)
        self.sequence = [1, 2, 3, 4, 5]
        self.unit = base_bet
    
    def get_bet(self):
        """
        Return the current bet amount (sum of first and last elements).
        
        Returns:
            float: The current bet amount.
        """
        if len(self.sequence) == 0:
            return self.unit
        if len(self.sequence) == 1:
            return self.unit * self.sequence[0]
        return self.unit * (self.sequence[0] + self.sequence[-1])
    
    def update_bet(self, win):
        """
        Update sequence according to Labouchère strategy.
        On loss: add the sum of first and last elements to the end.
        On win: remove first and last elements.
        """
        if len(self.sequence) == 0:
            self.sequence = [1, 2, 3, 4, 5]
        
        if win:
            if len(self.sequence) > 0:
                self.sequence.pop(0)
            if len(self.sequence) > 0:
                self.sequence.pop()
        else:
            bet_amount = self.sequence[0] + (self.sequence[-1] if len(self.sequence) > 1 else self.sequence[0])
            self.sequence.append(bet_amount)
    
    def reset(self):
        """Reset Labouchère sequence."""
        self.sequence = [1, 2, 3, 4, 5]
        self.current_bet = self.unit

class OscarsGrind(BettingStrategy):
    """
    Oscar's Grind strategy: Increase bet by 1 unit after win (goal is to win 1 unit), reset after loss.
    """
    
    def __init__(self, base_bet):
        """
        Initialize Oscar's Grind strategy.
        
        Args:
            base_bet (float): The base bet amount.
        """
        super().__init__(base_bet)
        self.unit = base_bet
        self.profit_goal = self.unit
        self.session_profit = 0
    
    def update_bet(self, win):
        """
        Update bet according to Oscar's Grind strategy.
        On win: increase bet by 1 unit (if profit goal not reached).
        On loss: reset bet to 1 unit and reset profit.
        """
        if win:
            self.session_profit += self.current_bet
            if self.session_profit < self.profit_goal:
                self.current_bet += self.unit
        else:
            self.session_profit = 0
            self.current_bet = self.unit
    
    def reset(self):
        """Reset Oscar's Grind state."""
        self.current_bet = self.unit
        self.session_profit = 0
    
    def reset(self):
        """
        Reset strategy state for a new trial.
        """
        super().reset()
        self.index = 0