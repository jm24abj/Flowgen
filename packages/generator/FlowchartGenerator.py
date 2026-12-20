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

        self.nodeId = 0
        self.currentGraph = self.flowchart
        self.functions = {}

        self.flowchart["title"] = ast[0]["value"]["statement"]["value"]  # the first node in the ast is always the title

        self.registerAllFunction(ast) # need to pre make all functions before creating the flowchart for calls
        self.createAllFunctions(ast) # creates the flowchart for all functions 

        self.buildSequence([node for node in ast[1:] if node["type"] != "Function"]) # creates the flowchart for the main program

        print("Flowchart generation complete.")
        print("Edges:", self.flowchart["edges"])
        print("Nodes:", self.flowchart["nodes"])
        print("Subgraphs:", self.flowchart["subgraphs"])

        return self.flowchart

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

    def addNode(self, nodeType, label):

        node = {
            "id": self.nodeId,
            "type": nodeType,
            "label": str(label)
        }

        self.currentGraph["nodes"].append(node)

        self.nodeId += 1

        return node["id"]

    def addEdge(self, source, target, label="", edgeType="flow"):

        edge = {
            "source": source,
            "target": target,
            "label": label,
            "type": edgeType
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

            label = self.getText(node["statement"])
            process = self.addNode("process", label)
            return process, [process]
        
        elif nodeType == "FunctionCall":

            return self.constructFunctionCall(node)
        
        elif nodeType == "If":

            return self.constructIf(node)
        
        elif nodeType == "While":

            return self.constructWhile(node)
        
        elif nodeType == "For":
        
            return self.constructFor(node)
        
        elif nodeType == "Options":

            return self.contructOptions(node)
        
        elif nodeType == "IO":

            process = node["process"]
            label = self.getText(process["statement"])
            ioNode = self.addNode("io", label)
            return ioNode, [ioNode]
        
        else:
            raise ValueError(
                f"Unknown AST node type: {nodeType}"
            )

    def constructIf(self,node):

        # Logic dealing with the "IF"

        decisionNode = self.addNode("decision", self.getText(node["condition"]))

        ifEntryNode, ifExitNodes = self.buildSequence(node["body"]["statements"])

        mergeNode = self.addNode("merge", "")

        if ifEntryNode is not None:

            self.addEdge(decisionNode, ifEntryNode, label="Yes")

            for exitNode in ifExitNodes:
                self.addEdge(exitNode, mergeNode)
        else:
            self.addEdge(decisionNode, mergeNode, label="Yes")

        previousDecisionNode = decisionNode

        previousDecisionNode = self.constructElif(node,previousDecisionNode,mergeNode)
        self.constructElse(node,previousDecisionNode,mergeNode)

        return decisionNode, [mergeNode]

    def constructElif(self, node, previousDecisionNode, mergeNode):
        for elifNode in node.get("elif", []):

            elifDecisionNode = self.addNode("decision", self.getText(elifNode["condition"]))
            self.addEdge(previousDecisionNode, elifDecisionNode, label="No")

            elifEntryNode, elifExitNodes = self.buildSequence(elifNode["body"]["statements"])

            if elifEntryNode is not None:
                self.addEdge(elifDecisionNode, elifEntryNode, label="Yes")

                for exitNode in elifExitNodes:
                    self.addEdge(exitNode, mergeNode)
            else:
                self.addEdge(elifDecisionNode, mergeNode, label="Yes")

            previousDecisionNode = elifDecisionNode

        return previousDecisionNode

    def constructElse(self, node, previousDecisionNode, mergeNode):

        elseNode = node.get("else")

        if elseNode is not None:

            elseEntryNode, elseExitNodes = self.buildSequence(
                elseNode["body"]["statements"]
            )

            if elseEntryNode is not None:

                self.addEdge(previousDecisionNode, elseEntryNode, label="No")

                for exitNode in elseExitNodes:
                    self.addEdge(exitNode, mergeNode)

            else:
                self.addEdge(previousDecisionNode, mergeNode, label="No")

        else:
            self.addEdge(previousDecisionNode, mergeNode, label="No")

    def constructFor(self, node):

        variableInitializationNode = self.addNode("process", self.getText(node["initialisation"]))
        decisionNode = self.addNode("decision", self.getText(node["condition"]))
        incrementNode = self.addNode("process", self.getText(node["increment"]))

        merge = self.addNode("merge", "")

        self.addEdge(variableInitializationNode, decisionNode)

        forEntryNode, forExitNodes = self.buildSequence(node["body"]["statements"])

        if forEntryNode is not None:
            
            self.addEdge(decisionNode, forEntryNode, label="Yes")

            for exitNode in forExitNodes:
                self.addEdge(exitNode, incrementNode)

        else:
            self.addEdge(decisionNode, incrementNode, label="Yes")

        self.addEdge(incrementNode, decisionNode)
        self.addEdge(decisionNode, merge, label="No")

        return variableInitializationNode, [merge]

    def constructWhile(self, node):

        decisionNode = self.addNode("decision", "While " + self.getText(node["condition"]))

        whileEntryNode, whileExitNodes = self.buildSequence(node["body"]["statements"])

        mergeNode = self.addNode("merge", "")

        if whileEntryNode is not None:

            self.addEdge(decisionNode, whileEntryNode, label="Yes")

            for exitNode in whileExitNodes:
                self.addEdge(exitNode, decisionNode)

        else:
            self.addEdge(decisionNode, decisionNode, label="Yes")

        self.addEdge(decisionNode, mergeNode, label="No")

        return decisionNode, [mergeNode]

    def contructOptions(self, node):
        
        switchNode = self.addNode("switch", node["name"])

        mergeNode = self.addNode("merge", "") 

        for option in node["options"]:

            optionDescription = self.getText(option["name"])

            whileBody, whileExits = self.buildSequence(option["body"]["statements"])

            if whileBody is not None:

                self.addEdge(switchNode,whileBody,optionDescription)

                for exitNode in whileExits:
                    self.addEdge(exitNode, mergeNode)

            else:

                self.addEdge(switchNode,mergeNode,optionDescription)

        return switchNode, [mergeNode]

    def constructFunctionCall(self, node):

        functionName = self.getText(node["name"])

        arguments = [self.getText(arg) for arg in node["arguments"]]

        label = f"{functionName}({', '.join(arguments)})"

        callNode = self.addNode("functionCall", label)

        functionObject = self.functions.get(functionName)

        if functionObject is not None:

            self.addEdge(callNode, functionObject["id"], edgeType="functionCall")

        else:

            self.addEdge(callNode, None, edgeType="undetectedFunction")
            self.currentGraph["edges"][-1]["functionCall"]

        return callNode,[callNode]