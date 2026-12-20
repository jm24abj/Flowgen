import packages.compiler as Compiler
import packages.generator as Generator

ast = Compiler.compile("tests/src/valid/options.txt", prettyPrint=False)

flowchart = Generator.FlowchartGenerator()
flowchart.generate(ast)