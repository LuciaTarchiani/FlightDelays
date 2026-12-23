from model.model import Model

model = Model()
print("num nodi ", model.get_numNodi())
print("num archi ", model.get_numArchi())
model.buildGraph(5)
print("num nodi ", model.get_numNodi())
print("num archi ", model.get_numArchi())