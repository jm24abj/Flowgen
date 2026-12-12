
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

        self.flowchart["title"] = ast[0]["value"]["statement"]["value"]  # the first node in the ast is always the title

        for topLevelNode in ast[1:]: # skip the first node since it is the title
            
            if topLevelNode["type"] == "Function":

                self.createFunction(topLevelNode)
            
            else: # this isnt a function so must be in main graph
                pass


    def getText(self, node):

        if node is None:
            return ""

        if isinstance(node, str):
            return node

        if isinstance(node, dict):

            if "value" in node:
                return self.getText(node["value"])

            if "statement" in node:
                return self.getText(node["statement"])

        return str(node)

    def createFunction(self, node):

        name = self.getText(node["name"])

        if name in self.functions:
            raise ValueError(f"Function '{name}' already exists.")

        # function is valid and not a duplicate

        id = f"function_{len(self.functions)}"

        subgraph = {
            "id": id, 
            "title": name,
            "nodes": [],
            "edges": [],
        }

        self.functions[name] = subgraph
        self.flowchart["subgraphs"].append(subgraph)

        print(f"Created function '{name}' with id '{id}'.")