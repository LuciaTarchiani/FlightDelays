from model.model import Model

model = Model()
print("num nodi ", model.get_numNodi())
model.buildGraph(3)
print("num nodi ", model.get_numNodi())