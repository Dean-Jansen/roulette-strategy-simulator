#!/usr/bin/env python3
"""
Main entry point for the Roulette Strategy Simulator.
Provides both CLI menu-driven interface and command-line argument support.
"""

import argparse
import sys
from roulette_wheel import RouletteWheel
from strategies import Martingale, ConstantBet, Fibonacci, DAlembert, Labouchere, OscarsGrind
from monte_carlo import MonteCarloSimulator
from visualizer import Visualizer
from stats_analyzer import StatsAnalyzer
from cli_menu import InteractiveCLI, ResultsManager

STRATEGY_MAP = {
    "martingale": Martingale,
    "constant": ConstantBet,
    "fibonacci": Fibonacci,
    "dalembert": DAlembert,
    "labouchere": Labouchere,
    "oscarsgrind": OscarsGrind,
}

def run_single_simulation(strategy_key, wheel_type, params, output_prefix=None):
    """
    Run a single strategy simulation and display results.
    
    Args:
        strategy_key (str): Key of strategy to use
        wheel_type (str): Type of wheel ('american' or 'european')
        params (dict): Simulation parameters
        output_prefix (str, optional): Prefix for output files
    """
    # Initialize components
    wheel = RouletteWheel(wheel_type)
    strategy_class = STRATEGY_MAP[strategy_key]
    strategy = strategy_class(params["base_bet"])
    
    # Run simulation
    simulator = MonteCarloSimulator(
        wheel, strategy, 
        params["bankroll"], 
        params["max_bet"], 
        params["spins"], 
        params["trials"]
    )
    results = simulator.run()
    
    # Analyze results
    stats = StatsAnalyzer.analyze_results(results, wheel, params["bankroll"])
    
    # Print report
    report = StatsAnalyzer.format_stats_report(stats, strategy_key, wheel_type)
    print(report)
    
    # Save results
    ResultsManager.save_results(results, strategy_key, wheel_type, params, stats)
    
    # Generate visualizations
    visualizer = Visualizer()
    if output_prefix:
        visualizer.plot_trajectories(results, output_file=f"{output_prefix}_traj.png")
        visualizer.plot_histogram(results, output_file=f"{output_prefix}_hist.png")
    else:
        visualizer.plot_trajectories(results)
        visualizer.plot_histogram(results)

def compare_strategies(wheel_type, params, strategies=None):
    """
    Compare multiple strategies side-by-side.
    
    Args:
        wheel_type (str): Type of wheel
        params (dict): Simulation parameters
        strategies (list, optional): List of strategy keys. If None, all are used.
    """
    if strategies is None:
        strategies = list(STRATEGY_MAP.keys())
    
    all_results = {}
    all_stats = {}
    
    wheel = RouletteWheel(wheel_type)
    
    print(f"\nRunning comparison across {len(strategies)} strategies...")
    print("(This may take a moment)\n")
    
    for strategy_key in strategies:
        print(f"  Testing {strategy_key}...", end=" ", flush=True)
        
        strategy_class = STRATEGY_MAP[strategy_key]
        strategy = strategy_class(params["base_bet"])
        
        simulator = MonteCarloSimulator(
            wheel, strategy,
            params["bankroll"],
            params["max_bet"],
            params["spins"],
            params["trials"]
        )
        results = simulator.run()
        stats = StatsAnalyzer.analyze_results(results, wheel, params["bankroll"])
        
        all_results[strategy_key] = results
        all_stats[strategy_key] = stats
        print("✓")
    
    # Print comparison table
    print("\n" + "="*100)
    print("STRATEGY COMPARISON".center(100))
    print(f"Wheel: {wheel_type.upper()} | Trials: {params['trials']} | Spins: {params['spins']}".center(100))
    print("="*100 + "\n")
    
    # Header
    print(f"{'Strategy':<15} {'Avg Bankroll':>15} {'Bust Rate':>12} {'Profitable':>12} {'Win Rate':>12} {'Max Streak':>12}")
    print("-"*100)
    
    # Data rows
    for strategy_key in strategies:
        stats = all_stats[strategy_key]
        print(
            f"{strategy_key:<15} "
            f"${stats['avg_final_bankroll']:>14.2f} "
            f"{stats['bust_rate']:>11.1f}% "
            f"{stats['profitable_rate']:>11.1f}% "
            f"{stats['overall_win_rate']:>11.2f}% "
            f"{stats['max_winning_streak']:>11.0f}"
        )
    
    print("\n" + "="*100 + "\n")
    
    # Save comparison results
    ResultsManager.init_results_dir()
    import json
    from datetime import datetime
    from pathlib import Path
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    comparison_file = ResultsManager.RESULTS_DIR / f"comparison_{wheel_type}_{timestamp}.json"
    
    comparison_data = {
        "timestamp": timestamp,
        "wheel_type": wheel_type,
        "parameters": params,
        "strategies": list(strategies),
        "stats": all_stats,
    }
    
    with open(comparison_file, 'w') as f:
        json.dump(comparison_data, f, indent=2)
    
    print(f"Comparison saved to: {comparison_file}\n")

def interactive_mode():
    """Run the interactive menu-driven mode."""
    while True:
        choice = InteractiveCLI.main_menu()
        
        if choice == 0:  # Single strategy
            InteractiveCLI.print_header("Single Strategy Simulation")
            strategy = InteractiveCLI.display_strategy_menu()
            wheel_type = InteractiveCLI.display_wheel_menu()
            params = InteractiveCLI.get_simulation_params()
            run_single_simulation(strategy, wheel_type, params)
            input("\nPress Enter to continue...")
        
        elif choice == 1:  # Multiple strategies
            InteractiveCLI.print_header("Compare Multiple Strategies")
            wheel_type = InteractiveCLI.display_wheel_menu()
            params = InteractiveCLI.get_simulation_params()
            
            print("\nSelect strategies to compare:")
            strategies = list(STRATEGY_MAP.keys())
            selected = []
            
            for key in strategies:
                response = input(f"Include {key}? (y/n): ").strip().lower()
                if response == 'y':
                    selected.append(key)
            
            if selected:
                compare_strategies(wheel_type, params, selected)
            
            input("\nPress Enter to continue...")
        
        elif choice == 2:  # Quick preset comparison
            InteractiveCLI.print_header("Quick Comparison (Preset)")
            wheel_type = InteractiveCLI.display_wheel_menu()
            
            preset_params = {
                "bankroll": 1000,
                "base_bet": 10,
                "max_bet": 500,
                "spins": 100,
                "trials": 50,
            }
            
            compare_strategies(wheel_type, preset_params)
            input("\nPress Enter to continue...")
        
        elif choice == 3:  # Load results
            InteractiveCLI.print_header("Load Previous Results")
            data = ResultsManager.load_results()
            if data:
                stats = data.get("stats", {})
                strategy = data.get("strategy", "Unknown")
                wheel_type = data.get("wheel_type", "Unknown")
                report = StatsAnalyzer.format_stats_report(stats, strategy, wheel_type)
                print(report)
            
            input("\nPress Enter to continue...")
        
        elif choice == 4:  # Strategy info
            InteractiveCLI.print_header("Strategy Information")
            for key, desc in InteractiveCLI.STRATEGIES.items():
                print(f"\n{desc}")
                if key == "martingale":
                    print("  Classic doubling system. After a loss, double your bet. After a win, reset.")
                    print("  Risk: Can hit betting limits or bankroll depletion quickly.")
                elif key == "constant":
                    print("  Always bet the same amount. Baseline for comparison.")
                    print("  Expected: Steady loss aligned with house edge.")
                elif key == "fibonacci":
                    print("  Sequence: 1,1,2,3,5,8,13... Progress forward on loss, back two on win.")
                    print("  Risk: Slower progression than Martingale, but still risky long-term.")
                elif key == "dalembert":
                    print("  Increase bet by 1 unit on loss, decrease by 1 unit on win.")
                    print("  Risk: More conservative than Martingale but still doesn't beat house edge.")
                elif key == "labouchere":
                    print("  Work through sequence [1,2,3,4,5]. Bet sum of first and last.")
                    print("  Cross off numbers on win, add new on loss.")
                elif key == "oscarsgrind":
                    print("  Goal: Win 1 unit per session. Increase bet on win until goal reached.")
                    print("  Reset on loss. More conservative progression.")
            
            input("\nPress Enter to continue...")
        
        else:  # Exit
            print("\nThank you for using the Roulette Strategy Simulator!")
            sys.exit(0)

def main():
    """Main entry point supporting both CLI args and interactive mode."""
    parser = argparse.ArgumentParser(description="Roulette Strategy Simulator")
    parser.add_argument("--strategy", choices=list(STRATEGY_MAP.keys()), 
                        help="Betting strategy to use (interactive if not specified).")
    parser.add_argument("--wheel", choices=["american", "european"], default="american",
                        help="Wheel type (default: american)")
    parser.add_argument("--bankroll", type=float, default=1000, help="Initial bankroll amount.")
    parser.add_argument("--base_bet", type=float, default=10, help="Base bet amount per spin.")
    parser.add_argument("--max_bet", type=float, default=500, help="Maximum allowed bet per spin.")
    parser.add_argument("--spins", type=int, default=100, help="Number of spins per trial.")
    parser.add_argument("--trials", type=int, default=5, help="Number of trials to run.")
    parser.add_argument("--output", type=str, help="Output file prefix for plots.")
    parser.add_argument("--compare", nargs="+", help="Compare multiple strategies (list strategy names)")
    
    args = parser.parse_args()
    
    # If strategy specified, run CLI mode
    if args.strategy or args.compare:
        params = {
            "bankroll": args.bankroll,
            "base_bet": args.base_bet,
            "max_bet": args.max_bet,
            "spins": args.spins,
            "trials": args.trials,
        }
        
        if args.compare:
            compare_strategies(args.wheel, params, args.compare)
        else:
            run_single_simulation(args.strategy, args.wheel, params, args.output)
    else:
        # Interactive mode
        interactive_mode()

if __name__ == "__main__":
    main()
