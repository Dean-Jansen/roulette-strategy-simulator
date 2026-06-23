"""Statistical analysis and reporting for simulation results."""

class StatsAnalyzer:
    """Analyzes simulation results and generates comprehensive statistics."""
    
    @staticmethod
    def analyze_results(results, wheel, initial_bankroll):
        """
        Analyze simulation results and generate comprehensive statistics.
        
        Args:
            results (list): List of trial results from MonteCarloSimulator
            wheel (RouletteWheel): The roulette wheel used in simulation
            initial_bankroll (float): Initial bankroll for each trial
            
        Returns:
            dict: Comprehensive statistics dictionary
        """
        if not results:
            return {}
        
        final_bankrolls = [r["final_bankroll"] for r in results]
        busts = sum(1 for br in final_bankrolls if br <= 0)
        profitable = sum(1 for br in final_bankrolls if br > initial_bankroll)
        
        total_wins = sum(r.get("wins", 0) for r in results)
        total_losses = sum(r.get("losses", 0) for r in results)
        total_spins = total_wins + total_losses
        
        total_wagered = sum(r.get("total_wagered", 0) for r in results)
        
        stats = {
            "total_trials": len(results),
            "avg_final_bankroll": sum(final_bankrolls) / len(final_bankrolls),
            "median_final_bankroll": sorted(final_bankrolls)[len(final_bankrolls) // 2],
            "min_final_bankroll": min(final_bankrolls),
            "max_final_bankroll": max(final_bankrolls),
            "bust_rate": busts / len(results) * 100,
            "profitable_rate": profitable / len(results) * 100,
            "total_busts": busts,
            "total_profitable": profitable,
            "avg_spins_per_trial": total_spins / len(results) if results else 0,
            "total_wins": total_wins,
            "total_losses": total_losses,
            "overall_win_rate": total_wins / total_spins * 100 if total_spins > 0 else 0,
            "avg_wagered_per_trial": total_wagered / len(results) if results else 0,
            "total_wagered": total_wagered,
            "house_edge": wheel.get_house_edge() * 100,
            "max_winning_streak": max((r.get("max_winning_streak", 0) for r in results), default=0),
            "max_losing_streak": max((r.get("max_losing_streak", 0) for r in results), default=0),
            "avg_balance_swing": sum(r["max_bankroll"] - r["min_bankroll"] for r in results) / len(results),
        }
        
        # Calculate expected loss
        house_edge_ratio = wheel.get_house_edge()
        expected_loss = stats["avg_wagered_per_trial"] * house_edge_ratio
        stats["expected_loss_per_trial"] = expected_loss
        
        return stats
    
    @staticmethod
    def format_stats_report(stats, strategy_name, wheel_type):
        """
        Format statistics into a readable report string.
        
        Args:
            stats (dict): Statistics dictionary from analyze_results
            strategy_name (str): Name of the strategy tested
            wheel_type (str): Type of wheel ('american' or 'european')
            
        Returns:
            str: Formatted report
        """
        report = f"\n{'='*70}\n"
        report += f"STRATEGY: {strategy_name.upper()} | WHEEL: {wheel_type.upper()}\n"
        report += f"{'='*70}\n"
        
        report += f"\nBankroll Summary:\n"
        report += f"  Average Final Bankroll:  ${stats['avg_final_bankroll']:.2f}\n"
        report += f"  Median Final Bankroll:   ${stats['median_final_bankroll']:.2f}\n"
        report += f"  Range:                   ${stats['min_final_bankroll']:.2f} - ${stats['max_final_bankroll']:.2f}\n"
        
        report += f"\nOutcome Rates:\n"
        report += f"  Bust Rate:               {stats['bust_rate']:.1f}% ({stats['total_busts']}/{stats['total_trials']} trials)\n"
        report += f"  Profitable Rate:         {stats['profitable_rate']:.1f}% ({stats['total_profitable']}/{stats['total_trials']} trials)\n"
        
        report += f"\nBetting Performance:\n"
        report += f"  Avg Spins per Trial:     {stats['avg_spins_per_trial']:.1f}\n"
        report += f"  Overall Win Rate:        {stats['overall_win_rate']:.2f}%\n"
        report += f"  Total Wins/Losses:       {stats['total_wins']}/{stats['total_losses']}\n"
        
        report += f"\nWagering & House Edge:\n"
        report += f"  Avg Wagered per Trial:   ${stats['avg_wagered_per_trial']:.2f}\n"
        report += f"  House Edge:              {stats['house_edge']:.2f}%\n"
        report += f"  Expected Loss/Trial:     ${stats['expected_loss_per_trial']:.2f}\n"
        
        report += f"\nStreak Analysis:\n"
        report += f"  Max Winning Streak:      {stats['max_winning_streak']} spins\n"
        report += f"  Max Losing Streak:       {stats['max_losing_streak']} spins\n"
        report += f"  Avg Balance Swing:       ${stats['avg_balance_swing']:.2f}\n"
        
        report += f"\n{'='*70}\n"
        
        return report
