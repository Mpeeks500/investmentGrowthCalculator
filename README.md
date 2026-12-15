# Investment Growth Calculator
Another quick project utilizing the TVM interface.

When running TVMCommandLine.py in the terminal, a user will be prompted to enter 4 variables. One is to be left as "U," for unknown, and it is calculated and printed out into the terminal. The variables are:
- Present Value (PV): The initial value of the investment (must be a positive number)
- Future Value (FV): The predicted future value of the investment (must be a positive number)
- Interest Rate (i): How much does the investment grow by per period (cannot be negative)
- Number of periods (n): How many periods does the investment for (must be a positive integer)

TVMCalculator.py contains the function used by TVMCommandLine.py to calculate the remaining variable.

calculatorFunctions.py contains the 4 equations required to calculate for each of the potential unknowns.

The remaining files are all Unit Tests for ensuring each of the above python files works.
