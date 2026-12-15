from antlr4 import *
from ProjectGrammarLexer import ProjectGrammarLexer
from ProjectGrammarParser import ProjectGrammarParser
from ProjectGrammarListener import ProjectGrammarListener


def main(input_file):
    input_stream = FileStream(input_file)
    lexer = ProjectGrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = ProjectGrammarParser(stream)
    tree = parser.program()

    listener = ProjectGrammarListener()
    walker = ParseTreeWalker()
    walker.walk(listener, tree)

    with open("../main.c", "w") as output_file:
        output_file.write("\n".join(listener.code))


if __name__ == "__main__":
    main("../test/temp.jl")
