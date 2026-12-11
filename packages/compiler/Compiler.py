from . import Lexer as Lexer
from . import Parser as Parser
from . import ASTPrinter as ASTPrinter

def compile(file_path):

    # Gather the source code from the file

    file = open(file_path, "r")
    sourceCode = file.read()
    file.close()

    # Tokenize the source code using the lexer

    tokens = Lexer.lexer(sourceCode)
    ast = Parser(tokens).parse()

    printer = ASTPrinter.AstPrinter()
    printer.printAst(ast)