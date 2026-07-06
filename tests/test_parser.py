import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from assembler.parser import Parser


class ParserTests(unittest.TestCase):
    def test_parser_strips_comments_and_whitespace(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "sample.asm"
            source.write_text(
                """
                // full line comment
                @2   // inline comment
                D = A

                (LOOP)
                0;JMP
                """,
                encoding="utf-8",
            )

            parser = Parser(source)
            lines = []
            while parser.has_more_instructions():
                lines.append(parser.advance().raw)

            self.assertEqual(lines, ["@2", "D=A", "(LOOP)", "0;JMP"])

    def test_parser_breaks_c_instruction_parts(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "sample.asm"
            source.write_text("MD=D+1;JGT\n", encoding="utf-8")

            parser = Parser(source)
            instruction = parser.advance()

            self.assertEqual(instruction.instruction_type(), "C_INSTRUCTION")
            self.assertEqual(instruction.dest(), "MD")
            self.assertEqual(instruction.comp(), "D+1")
            self.assertEqual(instruction.jump(), "JGT")


if __name__ == "__main__":
    unittest.main()
