# Roulette Strategy Simulator

Test roulette betting strategies without losing real money. Run simulations, analyze results, and see why most systems fail against the house edge.

## What's Included

**Betting Strategies** (6 total)
1. Martingale - classic doubling system (double on loss, reset on win)
2. Constant Bet - fixed bet every spin (good baseline for comparison)
3. Fibonacci - sequence-based progression with two-step-back recovery
4. D'Alembert - add/subtract 1 unit per spin (more conservative)
5. Labouchère - cancellation system working through number sequences
6. Oscar's Grind - progressive betting with 1 unit profit goal

**Wheel Types**
- American (38 pockets, 2.70% edge)
- European (37 pockets, 2.70% edge)

**Simulation Features**
- Monte Carlo engine for statistically valid results
- Bankroll tracking with balance history and streak detection
- Detailed stats: win rates, bust rates, expected losses
- Both interactive CLI and command-line argument support
- Save/load results as JSON
- Charts (matplotlib) and terminal graphs (ASCII)

## Quick Start

### Interactive Mode (Recommended)
```bash
python simulator.py
```

Launches an interactive menu where you can:
- Run simulations with your chosen parameters
- Compare multiple strategies
- View strategy information
- Load and review previous results

### Command-Line Mode

Run a single strategy:
```bash
python simulator.py --strategy martingale --wheel american --trials 50 --spins 100 --bankroll 1000
```

Compare multiple strategies:
```bash
python simulator.py --compare martingale constant fibonacci --wheel european --trials 50
```

## Setup

```bash
# Clone the repo
git clone https://github.com/Dean-Jansen/roulette-strategy-simulator.git
cd roulette-strategy-simulator

# Install dependencies
pip install -r requirements.txt
```

## Command-Line Options

- `--strategy`: Strategy name (martingale, constant, fibonacci, dalembert, labouchere, oscarsgrind)
- `--wheel`: Wheel type (american, european) - default: american
- `--bankroll`: Starting money - default: 1000
- `--base_bet`: Bet amount per spin - default: 10
- `--max_bet`: Maximum bet allowed - default: 500
- `--spins`: Spins per trial - default: 100
- `--trials`: Number of trials - default: 5
- `--output`: Prefix for saving plots
- `--compare`: List of strategies to compare

## Output Examples

### Statistical Report
```
======================================================================
STRATEGY: MARTINGALE | WHEEL: AMERICAN
======================================================================

Bankroll Summary:
  Average Final Bankroll:  $892.50
  Median Final Bankroll:   $750.00
  Range:                   -$500.00 - $1500.00

Outcome Rates:
  Bust Rate:               15.0% (3/20 trials)
  Profitable Rate:         25.0% (5/20 trials)

Betting Performance:
  Avg Spins per Trial:     87.3
  Overall Win Rate:        48.92%
  Total Wins/Losses:       853/893

Wagering & House Edge:
  Avg Wagered per Trial:   $1250.50
  House Edge:              2.70%
  Expected Loss/Trial:     $33.76

Streak Analysis:
  Max Winning Streak:      12 spins
  Max Losing Streak:       7 spins
  Avg Balance Swing:       $523.25
```

## Project Structure

```
.
├── simulator.py              # Main entry point (interactive + CLI)
├── roulette_wheel.py         # Roulette wheel simulation
├── strategies.py             # Betting strategy implementations (6 strategies)
├── monte_carlo.py            # Monte Carlo simulation engine
├── stats_analyzer.py         # Statistical analysis and reporting
├── visualizer.py             # Visualization (matplotlib + ASCII)
├── cli_menu.py               # Interactive CLI menu system
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Understanding the Results

**Bust Rate** - percentage of trials where you ran out of money
**Profitable Rate** - how often you ended with more than you started
**Win Rate** - percentage of individual spins won (roughly 48.6% for red/black)
**Expected Loss** - house edge × total amount wagered

## Why Strategies Fail

The fundamental problem: every bet on red or black loses 2.70% in expected value. You can't change the math.

Doubling systems like Martingale hit limits. Table caps prevent infinite doubling. Losing streaks hit hard and fast. You run out of money before you recover.



## Requirements

- Python 3.8+
- numpy 1.26.4+
- matplotlib 3.8.2+

## Why This Matters

The simulator is meant to be educational. After running a few simulations, you'll see firsthand:
- How probability and variance actually work
- Why no betting system can beat the math
- What the house edge really means
- How quickly a losing streak can wipe out a bankroll

## Adding Your Own Strategy

To add a new betting system:

1. Create a class in `strategies.py` that inherits from `BettingStrategy`
2. Implement `get_bet()` and `update_bet()` methods
3. Add the strategy to `STRATEGY_MAP` in `simulator.py`
4. Add it to `InteractiveCLI.STRATEGIES` in `cli_menu.py`

## License

This project is open source and available under the MIT License.

## Note

This is for learning. Don't treat any of this as actual gambling advice. The simulator demonstrates why betting systems don't work—not because they're flawed implementations, but because the math doesn't allow them to beat the house. Gamble responsibly, if at all.
