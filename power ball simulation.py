import random  # For generating random numbers
import json    # For saving/loading results
import os      # For checking if results file exists

white_possibilities = list(range(1, 70))  # Possible white ball numbers (1-69)
red_possibilities = list(range(1, 27))    # Possible red ball numbers (1-26)
# Configuration: change these to simulate more/less tickets/drawings
tickets_per_drawwing = 10  # Number of tickets per drawing
num_drawings = 100         # Number of drawings per run
# File to store cumulative results
results_file = "powerball_results.json"  # File to store cumulative results
# Load previous results if file exists, otherwise start fresh
if os.path.exists(results_file):
    with open(results_file, "r") as f:
        data = json.load(f)
        total_spent = data.get("total_spent", 0)
        earnings = data.get("earnings", 0)
        times_won = data.get("times_won", {
            "5++P": 0,  # 5 white balls + Powerball (Jackpot)
            "5": 0,     # 5 white balls, no Powerball
            "4+P": 0,   # 4 white balls + Powerball
            "4": 0,     # 4 white balls
            "3+P": 0,   # 3 white balls + Powerball
            "3": 0,     # 3 white balls
            "2+P": 0,   # 2 white balls + Powerball
            "1+P": 0,   # 1 white ball + Powerball
            "P": 0,     # Only Powerball
            "0": 0,     # No win
        })
else:
    total_spent = 0
    earnings = 0
    times_won = {
        "5++P": 0,
        "5": 0,
        "4+P": 0,
        "4": 0,
        "3+P": 0,
        "3": 0,
        "2+P": 0,
        "1+P": 0,
        "P": 0,
        "0": 0,
    }
# Function to calculate winning amount based on matches
def calc_win_amt(my_numbers, winning_numbers):
    """
    Compare your ticket to the winning numbers and return the prize amount.
    Returns the amount won for this ticket.
    """
    win_amt = 0
    # Count how many white balls match
    white_matches = len(set(my_numbers["whites"]) & set(winning_numbers["whites"]))
    # Check if Powerball matches
    power_match = my_numbers["red"] == winning_numbers["red"]

    # Powerball prize rules (approximate, not including Power Play)
    if white_matches == 5 and power_match:
        win_amt = 100000000  # Jackpot (example, actual varies)
    elif white_matches == 5:
        win_amt = 1000000
    elif white_matches == 4 and power_match:
        win_amt = 50000
    elif white_matches == 4:
        win_amt = 100
    elif white_matches == 3 and power_match:
        win_amt = 100
    elif white_matches == 3:
        win_amt = 7
    elif white_matches == 2 and power_match:
        win_amt = 7
    elif white_matches == 1 and power_match:
        win_amt = 4
    elif white_matches == 0 and power_match:
        win_amt = 4
    else:
        win_amt = 0
    return win_amt


for drawing in range(num_drawings):
    # Generate winning numbers for this drawing
    white_drawing = random.sample(white_possibilities, k=5)
    red_drawing = random.choice(red_possibilities)
    winning_numbers = {"whites": white_drawing, "red": red_drawing}

    for ticket in range(tickets_per_drawwing):
        # Each ticket costs $2
        total_spent += 2
        # Generate your ticket's numbers
        my_whites = set(random.sample(white_possibilities, k=5))
        my_red = random.choice(red_possibilities)
        my_numbers = {"whites": my_whites, "red": my_red}

        # Calculate winnings for this ticket
        win_amt = calc_win_amt(my_numbers, winning_numbers)
        earnings += win_amt
        if win_amt > 0:
            print(f"Winning Numbers: {winning_numbers}")
            print(f"My Numbers: {my_numbers}")
            print(f"Win Amount: ${win_amt}")
        # Track how many times each prize tier is won
        # For now, just incrementing "0" for no win as a placeholder
        times_won["0"] += 1
print(f"Total Spent: ${total_spent}")
print(f"Earnings: ${earnings}")
print(f"Profit/Loss: ${earnings - total_spent}")
print(f"Times Won: {times_won}")
# Save cumulative results to file for next run
with open(results_file, "w") as f:
    json.dump({
        "total_spent": total_spent,
        "earnings": earnings,
        "times_won": times_won
    }, f, indent=2)
# Powerball Lottery Simulation
# This script simulates purchasing Powerball lottery tickets and calculates earnings based on random drawings.
#
# How it works:
# - Simulates a number of Powerball drawings (num_drawings)
# - For each drawing, generates random winning numbers
# - For each ticket, generates your random numbers and checks for matches
# - Calculates winnings based on standard Powerball rules
# - Tracks total spent, earnings, and win counts
# - Results are saved and accumulate after each run