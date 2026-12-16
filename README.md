# Teaching Language to C Compiler

An ANTLR coursework compiler for a small language with C-like syntax. The grammar describes its functions, expressions, and control flow. A custom Python listener emits C from the parse tree.

## Problem and solution

Translate a program written in the course's small source language into compilable C. The generated ANTLR lexer turns the source text into tokens. The parser checks those tokens against the grammar and builds a parse tree. A custom listener walks the tree and emits C text, including code for declarations, expressions, branches and loops. GCC then compiles the emitted source.

```mermaid
flowchart LR
    input["Coursework source file"] --> lexer["ANTLR lexer"]
    lexer --> parser["Parse tree"]
    parser --> listener["C-emitting listener"]
    listener --> output["Generated C"]
    output --> compiler["GCC executable"]
```

## Run the toolchain

```powershell
python -m pip install -r requirements.txt
python src/main.py examples/temp.jl -o build/output.c
gcc build/output.c -o build/program.exe
```

The `examples/` directory contains the original source-language inputs. `ProjectGrammar.g4` is the grammar source and the packaged lexer and parser were generated with ANTLR 4.13.1.

## Verified example

Use [the integer countdown example](examples/intarith.jl) instead of `examples/temp.jl` in the first command that invokes the compiler. The initial variable is 5, the while loop prints and decrements it, and the trailing print shows the final zero. The generated C compiled and the executable printed `5 4 3 2 1 0`.

![Result of translating, compiling, and running intarith.jl](docs/toolchain-example.png)

[Grammar](ProjectGrammar.g4) · [Compiler entry point](src/main.py) · [Examples](examples/)

## Trace a loop and branch

The [parity example](examples/core016.jl) starts at 17 and repeatedly subtracts two until the value is zero or negative. The state ends at `-1`, so the condition `y < 0` takes the odd-number branch and prints `0`.

```powershell
python src/main.py examples/core016.jl -o build/parity.c
gcc build/parity.c -o build/parity.exe
.\build\parity.exe
```

```text
0
```

Inspect the emitted C to see how the source loop and conditional are lowered. The generated code stores values in a union-cell array. `LABEL_0` marks the beginning of the loop, an unconditional jump returns to it after subtraction, and a conditional jump exits to `LABEL_1`. Another conditional jump selects between the two print paths. Translation, GCC compilation, and execution were verified for this input.
