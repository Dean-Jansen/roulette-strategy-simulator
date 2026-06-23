"""Monte Carlo simulator for roulette strategies."""

class MonteCarloSimulator:
    """
    Runs Monte Carlo simulations for roulette strategies.
    Simulates multiple trials of a given betting strategy on a roulette wheel.
    Tracks bankroll history, minimum and maximum bankroll, and number of spins played.
    """
    
    def __init__(self, wheel, strategy, bankroll, max_bet, spins, trials):
        """
        Initialize the MonteCarloSimulator.
        
        Args:
            wheel (RouletteWheel): The roulette wheel to use for simulation.
            strategy (BettingStrategy): The betting strategy to simulate.
            bankroll (float): Initial bankroll amount.
            max_bet (float): Maximum allowed bet per spin.
            spins (int): Number of spins per trial.
            trials (int): Number of trials to run.
        """
        self.wheel = wheel
        self.strategy = strategy
        self.initial_bankroll = bankroll
        self.max_bet = max_bet
        self.spins = spins
        self.trials = trials
    
    def run_trial(self):
        """
        Run a single trial of the simulation.
        Simulates spins until bankroll is depleted or max bet is exceeded.
        
        Returns:
            dict: Trial results including history, stats, and streak info
        """
        bankroll = self.initial_bankroll
        history = [bankroll]
        min_bankroll = bankroll
        max_bankroll = bankroll
        wins = 0
        losses = 0
        total_wagered = 0
        
        # Ensure strategy state is reset for each trial if supported
        if hasattr(self.strategy, "reset"):
            try:
                self.strategy.reset()
            except Exception:
                self.strategy.current_bet = self.strategy.base_bet
        else:
            self.strategy.current_bet = self.strategy.base_bet
        
        # Track streaks
        current_streak = 0
        max_streak = 0
        max_losing_streak = 0
        
        # spins is number of spins per trial; iterate that many times
        for _ in range(int(self.spins)):
            bet = self.strategy.get_bet()
            if bankroll < bet or bet > self.max_bet:
                break  # Bust or hit table limit
            
            result = self.wheel.spin()
            win = (result == "red")  # Betting on red
            total_wagered += bet
            
            if win:
                bankroll += bet
                wins += 1
                current_streak = max(0, current_streak + 1)
                max_streak = max(max_streak, current_streak)
                self.strategy.update_bet(True)
            else:
                bankroll -= bet
                losses += 1
                current_streak = min(0, current_streak - 1)
                max_losing_streak = max(max_losing_streak, abs(current_streak))
                self.strategy.update_bet(False)
            
            history.append(bankroll)
            min_bankroll = min(min_bankroll, bankroll)
            max_bankroll = max(max_bankroll, bankroll)
            
            if bankroll < self.strategy.base_bet:
                break  # Cannot continue betting
        
        spins_played = len(history) - 1
        win_rate = wins / spins_played if spins_played > 0 else 0
        
        return {
            "history": history,
            "min_bankroll": min_bankroll,
            "max_bankroll": max_bankroll,
            "wins": wins,
            "losses": losses,
            "win_rate": win_rate,
            "total_wagered": total_wagered,
            "max_winning_streak": max_streak,
            "max_losing_streak": max_losing_streak,
        }
    
    def run(self):
        """
        Run all trials of the simulation.
        
        Returns:
            list: List of dictionaries containing results for each trial.
        """
        results = []
        for i in range(self.trials):
            trial_result = self.run_trial()
            trial_result["trial"] = i + 1
            trial_result["final_bankroll"] = trial_result["history"][-1]
            trial_result["spins_played"] = max(0, len(trial_result["history"]) - 1)
            results.append(trial_result)
        return results