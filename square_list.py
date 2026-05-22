# Author: Chloe Baker
# GitHub username: bakerc27_max
# Date: 05/22/2026
# Description: Replaces each value in a list of numbers with the square of that value
def square_list(number_values):
    """Replace each value in a list with its square."""

    for i in range(len(number_values)):
        number_values[i] = number_values[i] ** 2
        
#nums = [7, -3, 12, 9]
#square_list(nums)
#print(nums)