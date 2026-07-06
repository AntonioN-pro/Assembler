import unittest

from assembler.code import encode_a_instruction, encode_c_instruction


class CodeTests(unittest.TestCase):
    def test_encode_a_instruction(self):
        self.assertEqual(encode_a_instruction(0), "0000000000000000")
        self.assertEqual(encode_a_instruction(21), "0000000000010101")

    def test_encode_c_instruction(self):
        self.assertEqual(encode_c_instruction("D", "A", None), "1110110000010000")
        self.assertEqual(encode_c_instruction(None, "0", "JMP"), "1110101010000111")

    def test_encode_invalid_comp(self):
        with self.assertRaises(ValueError):
            encode_c_instruction("D", "A+2", None)


if __name__ == "__main__":
    unittest.main()
