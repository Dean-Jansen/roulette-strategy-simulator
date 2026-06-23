"""Interactive CLI menu and utilities for the roulette simulator."""

import json
import os
from datetime import datetime
from pathlib import Path

class InteractiveCLI:
    """Provides interactive menu-driven CLI for the roulette simulator."""
    
    STRATEGIES = {
        "martingale": "Martingale (Double on loss, reset on win)",
        "constant": "Constant Bet (Always bet the same)",
        "fibonacci": "Fibonacci (Sequence-based progression)",
        "dalembert": "D'Alembert (Add 1 unit on loss, subtract on win)",
        "labouchere": "Labouchère (Cancellation sequence system)",
        "oscarsgrind": "Oscar's Grind (Progressive on win until goal)",
    }
    
    WHEELS = {
        "american": "American (38 pockets, 2.70% house edge)",
        "european": "European (37 pockets, 2.70% house edge)",
    }
    
    @staticmethod
    def clear_screen():
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(title):
        """Print a formatted header."""
        print("\n" + "="*70)
        print(f"  {title}".center(70))
        print("="*70 + "\n")
    
    @staticmethod
    def print_menu(options, prompt="Select an option"):
        """Print a numbered menu and get user input."""
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        print()
        while True:
            try:
                choice = int(input(f"{prompt}: "))
                if 1 <= choice <= len(options):
                    return choice - 1
                else:
                    print(f"Invalid choice. Please select 1-{len(options)}.")
            except ValueError:
                print("Please enter a valid number.")
    
    @staticmethod
    def get_numeric_input(prompt, min_val=0, max_val=None):
        """Get validated numeric input from user."""
        while True:
            try:
                value = float(input(f"{prompt}: "))
                if value < min_val:
                    print(f"Value must be >= {min_val}.")
                    continue
                if max_val and value > max_val:
                    print(f"Value must be <= {max_val}.")
                    continue
                return value
            except ValueError:
                print("Please enter a valid number.")
    
    @staticmethod
    def get_int_input(prompt, min_val=1):
        """Get validated integer input from user."""
        while True:
            try:
                value = int(input(f"{prompt}: "))
                if value < min_val:
                    print(f"Value must be >= {min_val}.")
                    continue
                return value
            except ValueError:
                print("Please enter a valid integer.")
    
    @staticmethod
    def display_strategy_menu():
        """Display strategy selection menu."""
        strategies = list(InteractiveCLI.STRATEGIES.items())
        options = [v for k, v in strategies]
        
        InteractiveCLI.print_header("AVAILABLE STRATEGIES")
        choice = InteractiveCLI.print_menu(options, "Select strategy")
        return strategies[choice][0]
    
    @staticmethod
    def display_wheel_menu():
        """Display wheel type selection menu."""
        wheels = list(InteractiveCLI.WHEELS.items())
        options = [v for k, v in wheels]
        
        InteractiveCLI.print_header("AVAILABLE WHEEL TYPES")
        choice = InteractiveCLI.print_menu(options, "Select wheel type")
        return wheels[choice][0]
    
    @staticmethod
    def get_simulation_params():
        """Get simulation parameters from user."""
        print("\n" + "-"*70)
        print("SIMULATION PARAMETERS")
        print("-"*70)
        
        bankroll = InteractiveCLI.get_numeric_input("Initial Bankroll ($)", min_val=10)
        base_bet = InteractiveCLI.get_numeric_input("Base Bet Amount ($)", min_val=1, max_val=bankroll/2)
        max_bet = InteractiveCLI.get_numeric_input("Maximum Bet ($)", min_val=base_bet, max_val=bankroll*2)
        spins = InteractiveCLI.get_int_input("Number of Spins per Trial", min_val=10)
        trials = InteractiveCLI.get_int_input("Number of Trials", min_val=1)
        
        return {
            "bankroll": bankroll,
            "base_bet": base_bet,
            "max_bet": max_bet,
            "spins": spins,
            "trials": trials,
        }
    
    @staticmethod
    def main_menu():
        """Display the main menu."""
        InteractiveCLI.clear_screen()
        InteractiveCLI.print_header("ROULETTE STRATEGY SIMULATOR")
        
        options = [
            "Run Single Strategy Simulation",
            "Compare Multiple Strategies",
            "Quick Comparison (Preset)",
            "Load Previous Results",
            "View Strategy Information",
            "Exit",
        ]
        
        choice = InteractiveCLI.print_menu(options, "Main Menu")
        return choice

class ResultsManager:
    """Manages saving and loading simulation results."""
    
    RESULTS_DIR = Path("simulation_results")
    
    @staticmethod
    def init_results_dir():
        """Initialize results directory if it doesn't exist."""
        ResultsManager.RESULTS_DIR.mkdir(exist_ok=True)
    
    @staticmethod
    def save_results(results, strategy_name, wheel_type, params, stats):
        """
        Save simulation results to a JSON file.
        
        Args:
            results (list): Trial results from simulator
            strategy_name (str): Name of strategy tested
            wheel_type (str): Type of wheel used
            params (dict): Simulation parameters
            stats (dict): Statistics from StatsAnalyzer
        """
        ResultsManager.init_results_dir()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{strategy_name}_{wheel_type}_{timestamp}.json"
        filepath = ResultsManager.RESULTS_DIR / filename
        
        # Convert results to JSON-serializable format
        serializable_results = []
        for r in results:
            r_copy = r.copy()
            r_copy["history"] = r_copy["history"]  # Lists are already JSON-serializable
            serializable_results.append(r_copy)
        
        data = {
            "timestamp": timestamp,
            "strategy": strategy_name,
            "wheel_type": wheel_type,
            "parameters": params,
            "results": serializable_results,
            "stats": stats,
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"\nResults saved to: {filepath}")
        return filepath
    
    @staticmethod
    def load_results(filename=None):
        """
        Load simulation results from a JSON file.
        
        Args:
            filename (str, optional): Specific file to load. If None, shows a list.
            
        Returns:
            dict: Loaded data or None if cancelled
        """
        ResultsManager.init_results_dir()
        
        result_files = list(ResultsManager.RESULTS_DIR.glob("*.json"))
        
        if not result_files:
            print("\nNo saved results found.")
            return None
        
        if filename is None:
            print("\nAvailable Results:")
            for i, f in enumerate(sorted(result_files, reverse=True)[:10], 1):
                print(f"  {i}. {f.name}")
            
            choice = int(input("\nSelect a file number (or 0 to cancel): "))
            if choice < 1 or choice > len(result_files):
                return None
            
            filepath = sorted(result_files, reverse=True)[choice - 1]
        else:
            filepath = ResultsManager.RESULTS_DIR / filename
        
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading file: {e}")
            return None
