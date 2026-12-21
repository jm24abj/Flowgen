import packages.compiler as Compiler
import packages.generator as Generator

ast = Compiler.compile("tests/src/valid/function.txt", prettyPrint=False)

flowchart = Generator.FlowchartGenerator()
flowchartConnections = flowchart.generate(ast)

print(flowchartConnections)