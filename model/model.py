import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.Graph()
        self._areoporti = DAO.getAllAirports()
        self._idMap = {}
        for a in self._areoporti:
            self._idMap[a.ID] = a

    def buildGraph(self,num):
        self._grafo.clear()
        id = DAO.getNodes(num)
        nodi = []
        for n in id:
            nodi.append(self._idMap[n])

        self._grafo.add_nodes_from(nodi)
        self.add_edges()

    def add_edges(self):
        edges = DAO.getAllEdgesPesati()
        for a in edges:
            a1 = self._idMap[a[0]]
            a2 = self._idMap[a[1]]
            peso = a[2]
            if a1 in self._grafo and a2 in self._grafo:
                self._grafo.add_edge(a1, a2, weight=peso)


    def get_numNodi(self):
        return len(self._grafo.nodes)

    def get_numArchi(self):
        return len(self._grafo.edges)