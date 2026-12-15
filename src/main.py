import argparse
from pathlib import Path

from antlr4 import *
from ProjectGrammarLexer import ProjectGrammarLexer
from ProjectGrammarParser import ProjectGrammarParser
from ProjectGrammarListener import ProjectGrammarListener


def translate(input_file, output_file):
    input_stream = FileStream(str(input_file), encoding="utf-8")
    lexer = ProjectGrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = ProjectGrammarParser(stream)
    tree = parser.program()

    if parser.getNumberOfSyntaxErrors():
        raise SystemExit("The source contains syntax errors.")

    listener = ProjectGrammarListener()
    walker = ParseTreeWalker()
    walker.walk(listener, tree)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text("\n".join(listener.code) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Translate a coursework program to C.")
    parser.add_argument("source", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=Path("build/output.c"))
    args = parser.parse_args()
    translate(args.source, args.output)
