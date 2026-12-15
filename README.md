# Teaching Language to C Compiler

An ANTLR coursework compiler for a small language with C-like syntax. The grammar describes its functions, expressions, and control flow. A custom Python listener emits C from the parse tree.

```powershell
python -m pip install -r requirements.txt
python src/main.py examples/temp.jl -o build/output.c
gcc build/output.c -o build/program.exe
```

The `examples/` directory contains the original source-language inputs. `ProjectGrammar.g4` is the grammar source and the packaged lexer and parser were generated with ANTLR 4.13.1.
