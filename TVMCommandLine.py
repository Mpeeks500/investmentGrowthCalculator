"""Command-line interface for the time-value-of-money calculator."""

from TVMCalculator import TVM


def main():
	labels = ("Present Value", "Future Value", "interest", "number of periods")
	arguments = []
	unknown = None

	for label in labels:
		value = input(f"{label}: ").strip()
		if value.upper() == "U":
			if unknown is not None:
				raise ValueError("Enter U for exactly one argument.")
			unknown = label
			arguments.append(None)
		else:
			arguments.append(float(value))

	if unknown is None:
		raise ValueError("Enter U for exactly one argument.")

	result = TVM(*arguments)
	if unknown == "interest":
		print(f"{unknown}: {result * 100:.2f}%")
	elif unknown in ("Present Value", "Future Value"):
		print(f"{unknown}: ${result:.2f}")
	else:
		print(f"{unknown}: {result:.2f}")


if __name__ == "__main__":
	main()
