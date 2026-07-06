from __future__ import annotations

from pathlib import Path

from assembler.code import encode_a_instruction, encode_c_instruction
from assembler.parser import Parser
from assembler.symbol_table import SymbolTable


def _first_pass(input_file: Path, symbols: SymbolTable) -> None:
    parser = Parser(input_file)
    rom_address = 0

    while parser.has_more_instructions():
        instruction = parser.advance()
        if instruction.instruction_type() == "LABEL":
            symbols.add_entry(instruction.symbol(), rom_address)
        else:
            rom_address += 1


def assemble(input_file: str | Path, output_file: str | Path | None = None) -> Path:
    input_path = Path(input_file)
    if output_file is None:
        output_path = input_path.with_suffix(".hack")
    else:
        output_path = Path(output_file)

    symbols = SymbolTable()
    _first_pass(input_path, symbols)

    parser = Parser(input_path)
    output_lines: list[str] = []

    while parser.has_more_instructions():
        instruction = parser.advance()
        instruction_type = instruction.instruction_type()

        if instruction_type == "LABEL":
            continue

        if instruction_type == "A_INSTRUCTION":
            symbol = instruction.symbol()
            if symbol.isdigit():
                value = int(symbol)
            else:
                value = symbols.add_variable(symbol)
            output_lines.append(encode_a_instruction(value))
            continue

        output_lines.append(
            encode_c_instruction(
                dest=instruction.dest(),
                comp=instruction.comp(),
                jump=instruction.jump(),
            )
        )

    output_path.write_text("\n".join(output_lines) + "\n", encoding="utf-8")
    return output_path
