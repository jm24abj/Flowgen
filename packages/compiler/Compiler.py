from . import Lexer as Lexer
from . import Parser as Parser
from . import ASTPrinter as ASTPrinter

def compile(filePath, prettyPrint=False) -> list:

    # Gather the source code from the file

    file = open(filePath, "r")
    sourceCode = file.read()
    file.close()

    # Tokenize the source code using the lexer

    tokens = Lexer.lexer(sourceCode)
    ast = Parser.Parser(tokens).parse()

    if prettyPrint:
        printer = ASTPrinter.AstPrinter()
        printer.printAst(ast)

    return ast