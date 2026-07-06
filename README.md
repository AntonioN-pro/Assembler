# Assembler Hack
## Nand2Tetris – Project 6

Implementação de um **Assembler para a arquitetura Hack**, desenvolvido como parte do Project 6 do curso **Nand2Tetris**.

O programa traduz arquivos escritos em **Assembly Hack (.asm)** para **código de máquina Hack (.hack)**, permitindo sua execução no CPU Emulator.

---

# Integrantes

- Gabriel Mesquita Torres — 2022020390
- Antônio Neto de Moura Melo — 20250071160

---

# Linguagem

- Python 3.11

A linguagem foi escolhida por oferecer uma implementação simples, legível e modular, facilitando a separação dos componentes do assembler.

---

# Objetivo

O assembler realiza a tradução completa de programas escritos em Assembly Hack para linguagem de máquina, implementando:

- Tradução de A-Instructions
- Tradução de C-Instructions
- Resolução de Labels
- Resolução de Variáveis
- Tabela de símbolos completa
- Arquitetura em duas passagens

---

# Arquitetura

O projeto foi dividido em módulos independentes.

```
assembler/
│
├── assembler.py      # Coordena toda a tradução
├── parser.py         # Leitura e análise das instruções
├── symbol_table.py   # Gerenciamento dos símbolos
├── code.py           # Conversão para código binário
└── __init__.py

main.py               # Interface de linha de comando

tests/
├── test_parser.py
├── test_code.py
└── test_assembler.py
```

Cada módulo possui uma responsabilidade específica, facilitando manutenção, testes e reutilização.

---

# Funcionamento

O assembler utiliza **duas passagens** sobre o arquivo Assembly.

## Primeira Passagem

Nesta etapa são identificados todos os Labels.

Exemplo:

```
(LOOP)
```

O símbolo é armazenado juntamente com o endereço ROM correspondente.

---

## Segunda Passagem

Na segunda leitura são traduzidas todas as instruções.

Durante essa etapa:

- Variáveis são alocadas a partir do endereço 16.
- Labels são substituídos pelos respectivos endereços.
- As instruções são convertidas para binário.

---

# Componentes

## Parser

Responsável por:

- remover comentários
- remover linhas vazias
- identificar o tipo da instrução
- separar dest, comp e jump

---

## SymbolTable

Inicializa automaticamente:

- R0–R15
- SP
- LCL
- ARG
- THIS
- THAT
- SCREEN
- KBD

Também realiza o gerenciamento das variáveis criadas durante a tradução.

---

## Code

Converte instruções para binário utilizando tabelas de mapeamento.

### A-Instruction

```
@21
```

↓

```
0000000000010101
```

### C-Instruction

```
D=M
```

↓

```
1111110000010000
```

---

## Assembler

É o módulo responsável por integrar todos os componentes.

Fluxo de execução:

```
Arquivo .asm
      │
      ▼
 Primeira Passagem
      │
      ▼
Tabela de Símbolos
      │
      ▼
 Segunda Passagem
      │
      ▼
Arquivo .hack
```

---

# Como executar

## Criar ambiente virtual (opcional)

Windows

```
python -m venv .venv
.venv\Scripts\activate
```

Linux

```
python3 -m venv .venv
source .venv/bin/activate
```

---

## Executar

```
python main.py caminho/arquivo.asm
```

Exemplo

```
python main.py projects/06/add.asm
```

Também é possível definir o arquivo de saída:

```
python main.py entrada.asm -o saida.hack
```

---

# Testes

Todos os testes automatizados podem ser executados utilizando:

```
python -m unittest discover -s tests -v
```

Os testes verificam:

- Parser
- Conversão das instruções
- Tradução completa do assembler

---

# Exemplos

Entrada

```
@2
D=A
@3
D=D+A
@0
M=D
```

Saída

```
0000000000000010
1110110000010000
0000000000000011
1110000010010000
0000000000000000
1110001100001000
```

---

# Resultados

O assembler foi validado utilizando os programas disponibilizados pelo Project 6 do Nand2Tetris.

Entre eles:

- add.asm
- max.asm
- maxL.asm
- rect.asm

---

# Melhorias Futuras

- Interface gráfica
- Tradução em lote
- Relatórios de erros mais detalhados
- Mensagens de diagnóstico para Assembly inválido

---

# Vídeo de Apresentação

Link:

> https://drive.google.com/file/d/1KNaOUFE1EL4oKRuRMV7nXztkui51g9yb/view?usp=sharing

---

# Referências

- The Elements of Computing Systems
- Nand2Tetris
- Project 6 – Assembler
