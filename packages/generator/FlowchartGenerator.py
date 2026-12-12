
class FlowchartGenerator:

    def __init__(self):
        self.flowchart = {
            "title": "",
            "nodes": [],
            "edges": [],
            "subgraphs": []
        }

        self.node_id = 0
        self.current_graph = None
        self.functions = {}

    def generate(self, ast):

        self.flowchart = {
            "title": "",
            "nodes": [],
            "edges": [],
            "subgraphs": []
        }
