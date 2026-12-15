import ast
import builtins
import io
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


SCRIPT_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "TVMCommandLine.py")
)


class TVMCommandLineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isfile(SCRIPT_PATH):
            raise unittest.SkipTest("TVMCommandLine.py was not found")

    def test_script_is_valid_python_and_has_variables(self):
        """The program should parse and should assign variables used by it."""
        with open(SCRIPT_PATH, "r", encoding="utf-8") as source_file:
            source = source_file.read()

        tree = ast.parse(source, filename=SCRIPT_PATH)
        assigned_names = set()

        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        assigned_names.add(target.id)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                assigned_names.add(node.target.id)
            elif isinstance(node, ast.NamedExpr) and isinstance(node.target, ast.Name):
                assigned_names.add(node.target.id)

        self.assertTrue(assigned_names, "TVMCommandLine.py should define variables")

    def test_script_contains_output_print_statement(self):
        with open(SCRIPT_PATH, "r", encoding="utf-8") as source_file:
            tree = ast.parse(source_file.read(), filename=SCRIPT_PATH)

        print_calls = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "print"
        ]
        self.assertTrue(print_calls, "TVMCommandLine.py should print a result")

    def test_command_line_accepts_numeric_input_and_prints_output(self):
        numeric_answers = "1000\nU\n0.05\n10\n"
        result = subprocess.run(
            [sys.executable, SCRIPT_PATH],
            input=numeric_answers,
            text=True,
            capture_output=True,
            timeout=10,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        output = result.stdout.strip()
        self.assertIn("Future Value: $1628.89", output)

    def test_module_run_with_sample_values(self):
        """Run the script once and verify that its variables and result are usable."""
        import runpy

        output = io.StringIO()
        answers = iter(["1000", "U", "0.05", "10"])

        try:
            with patch.object(builtins, "input", side_effect=lambda _prompt="": next(answers, "1")), redirect_stdout(output):
                runpy.run_path(SCRIPT_PATH, run_name="__main__")
        except (EOFError, StopIteration, ValueError, TypeError, ZeroDivisionError) as error:
            self.fail("The script failed while processing numeric TVM input: %s" % error)

        printed = output.getvalue().strip()
        self.assertEqual(printed, "Future Value: $1628.89")


if __name__ == "__main__":
    unittest.main()
