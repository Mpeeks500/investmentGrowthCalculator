# Unit tests for the TVM function.

import unittest

from TVMCalculator import TVM


class TVMTests(unittest.TestCase):
	def test_future_value(self):
		self.assertAlmostEqual(
			TVM(1000, None, 0.05, 10),
			1628.8946268,
			places=2,
		)

	def test_present_value(self):
		self.assertAlmostEqual(
			TVM(None, 1000, 0.05, 5),
			783.5261665,
			places=2,
		)

	def test_interest_per_period(self):
		self.assertAlmostEqual(
			TVM(1000, 1628.8946268, None, 10),
			0.05,
			places=2,
		)

	def test_number_of_periods(self):
		self.assertAlmostEqual(
			TVM(1000, 1628.8946268, 0.05),
			10,
			places=2,
		)

	def test_future_value_at_zero_rate(self):
		self.assertAlmostEqual(
			TVM(1250, None, 0, 8), 1250, places=2
		)

	def test_present_value_at_zero_rate(self):
		self.assertAlmostEqual(
			TVM(None, 1250, 0, 8), 1250, places=2
		)


if __name__ == "__main__":
	unittest.main()
