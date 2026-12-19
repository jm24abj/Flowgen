class FlowchartGenerator:

    def __init__(self):
        self.flowchart = {
            "title": "",
            "nodes": [],
            "edges": [],
            "subgraphs": []
        }

        self.nodeId = 0
        self.currentGraph = None
        self.functions = {}

    def generate(self, ast):

        self.flowchart = {
            "title": "",
            "nodes": [],
            "edges": [],
            "subgraphs": []
        }

        self.flowchart["title"] = ast[0]["value"]["statement"]["value"]  # the first node in the ast is always the title

        self.registerAllFunction(ast) # need to pre make all functions before creating the flowchart for calls
        self.createAllFunctions() # creates the flowchart for all functions 

        self.createMainBody([node for node in ast[1:] if node["type"] != "Function"]) # creates the flowchart for the main program

        return self.flowchart

    def createMainBody(self, ast):
        for node in ast:
            print(node["type"])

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

    def addNode(self, node_type, label):

        node = {
            "id": self.nodeId,
            "type": node_type,
            "label": str(label)
        }

        self.currentGraph["nodes"].append(node)

        self.nodeId += 1

        return node["id"]

    def registerAllFunction(self, ast):
        for node in ast:
            if node["type"] == "Function":
                self.registerFunction(node)

    def registerFunction(self, node):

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

        print(f"Registered function '{name}' with id '{id}'.")

    def createAllFunctions(self):
        pass

    def createFunction(self, node):
        pass