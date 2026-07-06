from __future__ import annotations


COMP_TABLE = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "!D": "0001101",
    "!A": "0110001",
    "-D": "0001111",
    "-A": "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",
    "M": "1110000",
    "!M": "1110001",
    "-M": "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101",
}

DEST_TABLE = {
    None: "000",
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111",
}

JUMP_TABLE = {
    None: "000",
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}


def encode_a_instruction(value: int) -> str:
    if value < 0 or value > 32767:
        raise ValueError(f"A instruction value out of range: {value}")
    return "0" + format(value, "015b")


def encode_c_instruction(dest: str | None, comp: str, jump: str | None) -> str:
    if comp not in COMP_TABLE:
        raise ValueError(f"Invalid comp mnemonic: {comp}")
    if dest not in DEST_TABLE:
        raise ValueError(f"Invalid dest mnemonic: {dest}")
    if jump not in JUMP_TABLE:
        raise ValueError(f"Invalid jump mnemonic: {jump}")
    return "111" + COMP_TABLE[comp] + DEST_TABLE[dest] + JUMP_TABLE[jump]
