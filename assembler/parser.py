from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Instruction:
    raw: str

    def instruction_type(self) -> str:
        if self.raw.startswith("@"):
            return "A_INSTRUCTION"
        if self.raw.startswith("(") and self.raw.endswith(")"):
            return "LABEL"
        return "C_INSTRUCTION"

    def symbol(self) -> str:
        if self.instruction_type() == "A_INSTRUCTION":
            return self.raw[1:]
        if self.instruction_type() == "LABEL":
            return self.raw[1:-1]
        raise ValueError("C instructions do not have symbols")

    def dest(self) -> str | None:
        if self.instruction_type() != "C_INSTRUCTION":
            return None
        if "=" not in self.raw:
            return None
        return self.raw.split("=", maxsplit=1)[0]

    def comp(self) -> str:
        if self.instruction_type() != "C_INSTRUCTION":
            raise ValueError("Only C instructions have comp")
        expression = self.raw
        if "=" in expression:
            expression = expression.split("=", maxsplit=1)[1]
        if ";" in expression:
            expression = expression.split(";", maxsplit=1)[0]
        return expression

    def jump(self) -> str | None:
        if self.instruction_type() != "C_INSTRUCTION":
            return None
        if ";" not in self.raw:
            return None
        return self.raw.split(";", maxsplit=1)[1]


class Parser:
    def __init__(self, filename: str | Path):
        self.lines = self._clean_lines(Path(filename).read_text(encoding="utf-8").splitlines())
        self.index = 0

    @staticmethod
    def _clean_lines(lines: list[str]) -> list[str]:
        cleaned: list[str] = []
        for line in lines:
            content = "".join(line.split("//", maxsplit=1)[0].split())
            if content:
                cleaned.append(content)
        return cleaned

    def has_more_instructions(self) -> bool:
        return self.index < len(self.lines)

    def advance(self) -> Instruction:
        if not self.has_more_instructions():
            raise StopIteration("No more instructions")
        line = self.lines[self.index]
        self.index += 1
        return Instruction(line)
