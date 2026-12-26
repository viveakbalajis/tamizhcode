import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interpreter"))

from thamizhi import Interpreter


class InterpreterSmokeTests(unittest.TestCase):
    def test_assignment_and_arithmetic(self):
        output = []
        vm = Interpreter(output_fn=output.append)
        vm.run("எண் = 2 + 3\nஎண்-ஐ அச்சிடு.")
        self.assertEqual(vm.variables["எண்"], 5)
        self.assertEqual(output, [5])

    def test_while_loop(self):
        output = []
        vm = Interpreter(output_fn=output.append)
        vm.run(
            "எண் = 1\n"
            "(எண் <= 3) என்றிருக்கும் வரை\n"
            "    எண்-ஐ அச்சிடு.\n"
            "    எண் = எண் + 1\n"
            "முடி\n"
        )
        self.assertEqual(output, [1, 2, 3])

    def test_if_else(self):
        output = []
        vm = Interpreter(output_fn=output.append)
        vm.run(
            "வயது = 20\n"
            "(வயது >= 18) என்றால்\n"
            '    "பெரியவர்" என்று சொல்.\n'
            "இல்லையெனில்\n"
            '    "சிறுவர்" என்று சொல்.\n'
            "முடி\n"
        )
        self.assertEqual(output, ["பெரியவர்"])


if __name__ == "__main__":
    unittest.main()
