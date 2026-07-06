import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from assembler.assembler import assemble


class AssemblerTests(unittest.TestCase):
    def test_assemble_simple_program(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "add.asm"
            source.write_text(
                """
                @2
                D=A
                @3
                D=D+A
                @0
                M=D
                """,
                encoding="utf-8",
            )

            output = assemble(source)
            machine_code = output.read_text(encoding="utf-8").splitlines()

            self.assertEqual(
                machine_code,
                [
                    "0000000000000010",
                    "1110110000010000",
                    "0000000000000011",
                    "1110000010010000",
                    "0000000000000000",
                    "1110001100001000",
                ],
            )

    def test_assemble_resolves_labels_and_variables(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "labels.asm"
            source.write_text(
                """
                (LOOP)
                @i
                M=1
                @LOOP
                0;JMP
                """,
                encoding="utf-8",
            )

            output = assemble(source)
            machine_code = output.read_text(encoding="utf-8").splitlines()

            self.assertEqual(
                machine_code,
                [
                    "0000000000010000",
                    "1110111111001000",
                    "0000000000000000",
                    "1110101010000111",
                ],
            )


if __name__ == "__main__":
    unittest.main()
