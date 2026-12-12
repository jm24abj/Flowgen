import packages.compiler as Compiler
import packages.generator as Generator

ast = Compiler.compile("tests/src/valid/test2.txt", prettyPrint=True)

flowchart = Generator.FlowchartGenerator()
print(flowchart.generate(ast))