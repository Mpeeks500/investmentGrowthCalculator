import calculatorFunctions as cf

def TVM(present_value, future_value, interest_per_period, number_of_periods=None):
    """
    Calculate the missing value in the time value of money (TVM) equation.

    Parameters:
        present_value (float): The present value of the investment.
        future_value (float): The future value of the investment.
        interest_per_period (float): The interest rate per period (as a decimal).
        number_of_periods (float): The number of periods.

    Returns:
        float: The calculated missing value (present value, future value, interest per period, or number of periods).
    """
    if number_of_periods is None:
        # Calculate the number of periods if it's not provided.
        return cf.number_of_periods(present_value, future_value, interest_per_period)
    elif present_value is None:
        # Calculate the present value if it's not provided.
        return cf.present_value(future_value, interest_per_period, number_of_periods)
    elif future_value is None:
        # Calculate the future value if it's not provided.
        return cf.future_value(present_value, interest_per_period, number_of_periods)
    elif interest_per_period is None:
        # Calculate the interest per period if it's not provided.
        return cf.interest_per_period(present_value, future_value, number_of_periods)
    else:
        raise ValueError("At least one of present_value, future_value, interest_per_period, or number_of_periods must be None.")