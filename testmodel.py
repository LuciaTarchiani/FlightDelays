from model.model import Model

model = Model()
print("num nodi ", model.get_numNodi())
print("num archi ", model.get_numArchi())
model.buildGraph(3)
print("num nodi ", model.get_numNodi())
print("num archi ", model.get_numArchi())