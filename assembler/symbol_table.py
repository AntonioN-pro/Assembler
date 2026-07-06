from __future__ import annotations


class SymbolTable:
    def __init__(self):
        self.symbols = {
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
            "SCREEN": 16384,
            "KBD": 24576,
        }
        for i in range(16):
            self.symbols[f"R{i}"] = i
        self.next_address = 16

    def add_entry(self, symbol: str, address: int) -> None:
        self.symbols[symbol] = address

    def contains(self, symbol: str) -> bool:
        return symbol in self.symbols

    def add_variable(self, symbol: str) -> int:
        if symbol not in self.symbols:
            self.symbols[symbol] = self.next_address
            self.next_address += 1
        return self.symbols[symbol]

    def get_address(self, symbol: str) -> int:
        return self.symbols[symbol]
