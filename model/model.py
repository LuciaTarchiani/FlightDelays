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
            nodi.append(self._idMap[n[0]])

        self._grafo.add_nodes_from(nodi)

    def get_numNodi(self):
        return len(self._grafo.nodes)