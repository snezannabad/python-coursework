"""Calculate how large a safety-net fund needs to be to survive N months
of expenses growing at a fixed monthly rate, given a fixed monthly income.
"""
import math

SALARY = 5000       # Monthly income
SPEND = 6000         # Expenses in the first month
MONTHS = 10           # Number of months to cover without debt
INCREASE = 0.03     # Monthly growth rate of expenses


def calculate_safety_net(salary: float, spend: float, months: int, increase: float) -> int:
    """Return the minimum starting capital needed to cover `months` of
    growing expenses, given a fixed `salary`."""
    capital = 0
    current_spend = spend

    for _ in range(months):
        capital += current_spend - salary
        current_spend *= (1 + increase)

    return math.ceil(capital)


if __name__ == '__main__':
    result = calculate_safety_net(SALARY, SPEND, MONTHS, INCREASE)
    print(f"Safety net needed to cover {MONTHS} months without debt: {result}")
