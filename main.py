import packages.compiler as Compiler
import packages.generator as Generator

ast = Compiler.compile("tests/src/valid/test2.txt", prettyPrint=False)

flowchart = Generator.FlowchartGenerator()
flowchart.generate(ast)