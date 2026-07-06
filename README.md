# Assembler Hack (Nand2Tetris - Project 6)

## Integrantes

- Nome Completo 1 - RA/Matricula: PREENCHER
- Nome Completo 2 - RA/Matricula: PREENCHER

## Linguagem

- Python 3.11+ (testado no Windows)

## Visao Geral

Este projeto implementa um assembler para a linguagem Assembly Hack, traduzindo arquivos `.asm` para `.hack` em duas passagens:

1. Primeira passagem: coleta labels `(LOOP)` e registra enderecos ROM.
2. Segunda passagem: resolve variaveis/simbolos e gera codigo binario de 16 bits.

## Estrutura do Projeto

```text
assembler/
	__init__.py
	assembler.py      # orquestracao em duas passagens
	parser.py         # leitura e decomposicao de instrucoes
	symbol_table.py   # tabela de simbolos
	code.py           # encoding das instrucoes A e C
main.py             # CLI
tests/
	test_parser.py
	test_code.py
	test_assembler.py
```

## Build e Execucao

### 1. Criar ambiente virtual (opcional, recomendado)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Executar o assembler

```powershell
python main.py caminho\para\programa.asm
```

Isso gera automaticamente `programa.hack` no mesmo diretorio.

Para definir saida explicita:

```powershell
python main.py caminho\para\programa.asm -o caminho\para\saida.hack
```

## Exemplos de Uso

```powershell
python main.py projects\06\add.asm
python main.py projects\06\max.asm
```

## Testes

Executar testes automatizados:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

## Detalhes de Implementacao

- Parser remove comentarios e espacos, e identifica `A_INSTRUCTION`, `C_INSTRUCTION` e `LABEL`.
- SymbolTable inicia com simbolos predefinidos (`R0`-`R15`, `SP`, `LCL`, `ARG`, `THIS`, `THAT`, `SCREEN`, `KBD`).
- Variaveis novas sao alocadas a partir do endereco RAM `16`.
- C-instruction segue o formato `111accccccdddjjj` via tabelas de mapeamento.

## Video de Apresentacao

- Link: PREENCHER
