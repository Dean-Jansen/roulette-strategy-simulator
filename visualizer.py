import matplotlib.pyplot as plt

class Visualizer:
    """
    Generates plots for simulation results.
    Provides methods to plot bankroll trajectories and histograms of final bankrolls.
    Also includes ASCII art visualization functions.
    """
    
    def plot_trajectories(self, results, output_file=None):
        """
        Plot bankroll trajectories for all trials.
        
        Args:
            results (list): List of trial result dictionaries.
            output_file (str, optional): If provided, save plot to file, else show plot.
        """
        plt.figure(figsize=(10, 6))
        for result in results:
            plt.plot(result["history"], label=f"Trial {result['trial']}", alpha=0.7)
        plt.xlabel("Spin")
        plt.ylabel("Bankroll ($)")
        plt.title("Bankroll Trajectories Over Spins")
        plt.grid(True)
        plt.legend()
        if output_file:
            plt.savefig(output_file)
            print(f"Plot saved to {output_file}")
        else:
            plt.show()
        plt.close()
    
    def plot_histogram(self, results, output_file=None):
        """
        Plot histogram of final bankrolls from all trials.
        
        Args:
            results (list): List of trial result dictionaries.
            output_file (str, optional): If provided, save plot to file, else show plot.
        """
        final_bankrolls = [result["final_bankroll"] for result in results]
        plt.figure(figsize=(10, 6))
        plt.hist(final_bankrolls, bins=20, edgecolor="black")
        plt.xlabel("Final Bankroll ($)")
        plt.ylabel("Frequency")
        plt.title("Distribution of Final Bankrolls")
        plt.grid(True)
        if output_file:
            plt.savefig(output_file)
            print(f"Plot saved to {output_file}")
        else:
            plt.show()
        plt.close()
    
    @staticmethod
    def ascii_histogram(data, title="", width=50, height=15):
        """
        Generate ASCII histogram for terminal display.
        
        Args:
            data (list): List of numeric values
            title (str): Title of the histogram
            width (int): Width of the histogram in characters
            height (int): Height of the histogram in characters
        """
        if not data:
            return "No data to display"
        
        # Create bins
        min_val = min(data)
        max_val = max(data)
        bin_size = (max_val - min_val) / width if max_val != min_val else 1
        bins = [0] * width
        
        for val in data:
            if bin_size == 0:
                bin_idx = 0
            else:
                bin_idx = min(int((val - min_val) / bin_size), width - 1)
            bins[bin_idx] += 1
        
        max_count = max(bins) if bins else 1
        
        # Generate ASCII display
        output = "\n" + title.center(width + 20) + "\n"
        output += "-" * (width + 20) + "\n"
        
        for row in range(height, 0, -1):
            output += "│ "
            threshold = (row / height) * max_count
            for count in bins:
                if count >= threshold:
                    output += "█"
                else:
                    output += " "
            output += " │\n"
        
        output += "└" + "─" * (width + 2) + "┘\n"
        output += f"  Min: ${min_val:.2f}  |  Max: ${max_val:.2f}  |  Count: {len(data)}\n"
        
        return output
    
    @staticmethod
    def ascii_trajectory(history, width=70, height=15, title=""):
        """
        Generate ASCII line chart for bankroll trajectory.
        
        Args:
            history (list): Bankroll history
            width (int): Width in characters
            height (int): Height in characters
            title (str): Title of the chart
        """
        if not history or len(history) < 2:
            return "Insufficient data"
        
        # Normalize data to fit in chart
        min_val = min(history)
        max_val = max(history)
        range_val = max_val - min_val if max_val != min_val else 1
        
        # Reduce data points if too many
        step = max(1, len(history) // width)
        reduced_history = history[::step]
        
        # Create chart
        chart = []
        for row in range(height, 0, -1):
            line = "│ "
            threshold = min_val + (row / height) * range_val
            
            for i, val in enumerate(reduced_history):
                if i < width:
                    if val >= threshold - (range_val / height / 2):
                        line += "█"
                    else:
                        line += " "
            
            line += " │"
            chart.append(line)
        
        output = "\n" + title.center(width + 20) + "\n"
        output += "-" * (width + 20) + "\n"
        output += "\n".join(chart) + "\n"
        output += "└" + "─" * (width + 2) + "┘\n"
        output += f"Initial: ${history[0]:.2f} → Final: ${history[-1]:.2f} | Range: ${min_val:.2f} - ${max_val:.2f}\n"
        
        return output
    
    @staticmethod
    def print_strategy_comparison_ascii(stats_dict):
        """
        Print a text-based comparison table of strategies.
        
        Args:
            stats_dict (dict): Dictionary mapping strategy names to stats dictionaries
        """
        print("\n" + "="*100)
        print("STRATEGY COMPARISON (ASCII)".center(100))
        print("="*100 + "\n")
        
        # Header
        print(f"{'Strategy':<18} {'Avg Bankroll':>15} {'Bust Rate':>12} {'Profitable':>12} {'Win Rate':>12} {'Avg Wagered':>15}")
        print("-"*100)
        
        # Rows
        for strategy, stats in stats_dict.items():
            print(
                f"{strategy:<18} "
                f"${stats.get('avg_final_bankroll', 0):>14.2f} "
                f"{stats.get('bust_rate', 0):>11.1f}% "
                f"{stats.get('profitable_rate', 0):>11.1f}% "
                f"{stats.get('overall_win_rate', 0):>11.2f}% "
                f"${stats.get('avg_wagered_per_trial', 0):>14.2f}"
            )
        
        print("-"*100 + "\n")