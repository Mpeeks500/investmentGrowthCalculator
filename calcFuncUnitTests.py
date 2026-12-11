import inspect
import os
import sys
import unittest


# Ensure calculatorFunctions.py can be imported regardless of the test runner's
# current working directory.
TEST_DIR = os.path.dirname(os.path.abspath(__file__))
if TEST_DIR not in sys.path:
    sys.path.insert(0, TEST_DIR)

import calculatorFunctions


# Collect all public functions from calculatorFunctions.py for testing.
FUNCTIONS = [
    item
    for item in inspect.getmembers(calculatorFunctions, inspect.isfunction)
    if not item[0].startswith("_")
    and getattr(item[1], "__module__", None) == calculatorFunctions.__name__
]


# Define a test case class for the calculatorFunctions module.
class CalculatorFunctionsUnitTests(unittest.TestCase):
    def test_module_exports_four_functions(self):
        self.assertEqual(
            len(FUNCTIONS),
            4,
            "Expected exactly four public functions in calculatorFunctions.py",
        )


# Dynamically generate test methods for each public function in calculatorFunctions.py.
for function_name, function in FUNCTIONS:
    def make_test(fn_name, fn):
        def test_function(self):
            self.assertTrue(callable(fn))

            signature = inspect.signature(fn)
            sample_value_sets = (
                {
                    "present_value": 1000.0,
                    "future_value": 1629,
                    "interest_per_period": 0.05,
                    "number_of_periods": 10.0,
                },
                {
                    "present_value": 2500.0,
                    "future_value": 4024,
                    "interest_per_period": 0.05,
                    "number_of_periods": 10.0,
                },
                {
                    "present_value": 500.0,
                    "future_value": 1341,
                    "interest_per_period": 0.055,
                    "number_of_periods": 18.0,
                },
                {
                    "present_value": 750.0,
                    "future_value": 2000,
                    "interest_per_period": 0.08,
                    "number_of_periods": 12.5,
                },
                {
                    "present_value": 4000.0,
                    "future_value": 5000,
                    "interest_per_period": 0.03,
                    "number_of_periods": 7.5,
                },
                {
                    "present_value": 125.0,
                    "future_value": 1000,
                    "interest_per_period": 0.075,
                    "number_of_periods": 28.8,
                },
                {
                    "present_value": 3000.0,
                    "future_value": 3600,
                    "interest_per_period": 0.02,
                    "number_of_periods": 9.2,
                },
            )

            for sample_values in sample_value_sets:
                with self.subTest(sample_values=sample_values):
                    args = [
                        sample_values[parameter.name]
                        for parameter in signature.parameters.values()
                        if parameter.name in sample_values
                    ]

                    try:
                        result = fn(*args)
                    except Exception as exc:
                        self.fail(
                            f"{fn_name}{signature} raised {type(exc).__name__}: {exc}"
                        )

                    self.assertIsNotNone(result, f"{fn_name} returned None")

        test_function.__name__ = f"test_{function_name}_works"
        test_function.__doc__ = f"Verify {function_name} is callable and returns a result."
        return test_function

    setattr(
        CalculatorFunctionsUnitTests,
        f"test_{function_name}_works",
        make_test(function_name, function),
    )


if __name__ == "__main__":
    unittest.main()
