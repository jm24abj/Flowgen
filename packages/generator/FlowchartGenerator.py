
class FlowchartGenerator:

    def __init__(self):
        
        self.flowchart = {
            "title": "",
            "nodes": [],
            "edges": []
        }
    
    def generate(self, ast):
        print(ast)