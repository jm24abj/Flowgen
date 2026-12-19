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
        self.createAllFunctions(ast) # creates the flowchart for all functions 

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

    def addEdge(self, source, target, label="", edge_type="flow"):

        edge = {
            "source": source,
            "target": target,
            "label": label,
            "type": edge_type
        }

        self.currentGraph["edges"].append(edge)

    def registerAllFunction(self, ast):
        for node in ast[1:]:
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
            "entry": None,
            "exit": None
        }

        self.functions[name] = subgraph
        self.flowchart["subgraphs"].append(subgraph)

        print(f"Registered function '{name}' with id '{id}'.")

    def createAllFunctions(self, ast):
        for node in ast[1:]:
            if node["type"] == "Function":
                self.createFunction(node)

    def createFunction(self, node):

        name = self.getText(node["name"])
        subgraph = self.functions[name]

        previousGraph = self.currentGraph
        self.currentGraph = subgraph

        try:
            start = self.addNode("start", f"Start of {name}")
            end = self.addNode("end", f"End of {name}")

            entry, exits = self.buildSequence(node["body"]["statements"])

            if entry is not None:

                self.addEdge(start, entry)

                for exitNode in exits:
                    self.addEdge(exitNode, end)

            else:

                self.addEdge(start, end)

            subgraph["entry"] = start
            subgraph["exit"] = end
            
        finally:
            self.currentGraph = previousGraph

    # connects each statement together in its scope

    def buildSequence(self, statements): 

        entry = None
        previousExits = []

        for statement in statements:

            nodeEntry, nodeExits = self.buildStatement(statement)

            if nodeEntry is None:
                continue

            if entry is None:
                entry = nodeEntry

            for previous in previousExits:
                self.addEdge(previous, nodeEntry)

            previousExits = nodeExits

        return entry, previousExits

    # way the program detects the type of statement as each statement has different flowchart requirements
    
    def buildStatement(self, node): 

        nodeType = node.get("type")

        if nodeType == "Process":
            return None, []
        elif nodeType == "FunctionCall":
            return None, []
        elif nodeType == "If":
            return None, []
        elif nodeType == "While":
            return None, []
        elif nodeType == "For":
            return None, [] 
        elif nodeType == "Options":
            return None, []
        elif nodeType == "IO":
            return None, []
        else:
            raise ValueError(
                f"Unknown AST node type: {nodeType}"
            )