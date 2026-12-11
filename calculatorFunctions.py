# Contains functions for calculating present value, future value, interest per period, and number of periods for lump-sum investments.
import math

def present_value(future_value, interest_per_period, number_of_periods):
    """Calculate present value for a future lump sum."""
    if interest_per_period <= -1:
        raise ValueError("interest_per_period must be greater than -1")
    if number_of_periods < 0:
        raise ValueError("number_of_periods cannot be negative")

    return future_value / ((1 + interest_per_period) ** number_of_periods)


def future_value(present_value, interest_per_period, number_of_periods):
    """Calculate future value for a present lump sum."""
    if interest_per_period <= -1:
        raise ValueError("interest_per_period must be greater than -1")
    if number_of_periods < 0:
        raise ValueError("number_of_periods cannot be negative")

    return present_value * ((1 + interest_per_period) ** number_of_periods)


def interest_per_period(present_value, future_value, number_of_periods):
    """Calculate the periodic interest rate for a lump-sum investment."""
    if present_value <= 0 or future_value <= 0:
        raise ValueError("present_value and future_value must be positive")
    if number_of_periods <= 0:
        raise ValueError("number_of_periods must be positive")

    return (future_value / present_value) ** (1 / number_of_periods) - 1


def number_of_periods(present_value, future_value, interest_per_period):
    """Calculate the number of periods required for a lump-sum investment."""
    if present_value <= 0 or future_value <= 0:
        raise ValueError("present_value and future_value must be positive")
    if interest_per_period <= -1:
        raise ValueError("interest_per_period must be greater than -1")
    if interest_per_period == 0:
        if present_value == future_value:
            return 0
        raise ValueError("A zero interest rate cannot change the present value")

    periods = math.log(future_value / present_value) / math.log(1 + interest_per_period)
    if periods < 0:
        raise ValueError("The given values do not describe a future investment")
    return periods
