# Finance Safety Net Model

Calculates the minimum starting capital ("safety net") needed to survive a given number of months without going into debt, when monthly expenses grow at a fixed rate and income stays constant.

## Approach
Each month, the capital shortfall (expenses minus income) accumulates, and expenses grow by a fixed percentage. The function simulates this month by month and returns the total capital needed, rounded up to the nearest whole unit with `math.ceil`.

## How to run

## Result
Prints the minimum safety net required to cover the specified number of months without debt, given the salary, starting expenses, and monthly expense growth rate.
