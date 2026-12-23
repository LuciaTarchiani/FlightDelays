import copy

import networkx as nx
from networkx.algorithms.traversal import dfs_tree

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
        self.add_edges2()

    def add_edges(self):
        edges = DAO.getAllEdgesPesati()
        for a in edges:
            a1 = self._idMap[a[0]]
            a2 = self._idMap[a[1]]
            peso = a[2]
            if a1 in self._grafo and a2 in self._grafo:
                self._grafo.add_edge(a1, a2, weight=peso)

    def add_edges2(self):
        allTratte = DAO.getAllEdges2(self._idMap)
        # Queste tratte hanno 2 problemi :
        # 1) ho archi in entrambe le direzioni, dovrò fare la somma a mano
        # 2) ho archi tra areoporti che non sono nel grafo

        for t in allTratte:
            if t.aeroportoP in self._grafo and t.aeroportoA in self._grafo:
                # allora posso aggiungere l'arco
                if self._grafo.has_edge(t.aeroportoP, t.aeroportoA):
                    self._grafo[t.aeroportoP][t.aeroportoA]["weight"] += t.peso
                else:
                    self._grafo.add_edge(t.aeroportoP, t.aeroportoA, weight= t.peso)

    def add_edges3(self):
        allTratte = DAO.getAllEdges3(self._idMap)
        for t in allTratte:
            if t.aeroportoP in self._grafo and t.aeroportoA in self._grafo:
                self._grafo.add_edge(t.aeroportoP, t.aeroportoA, weight= t.peso)

    def getViciniOrdinati(self, source):
        # restituisce tutti i vicini di source ordinati per peso dell'arco
        # che collega source al vicino
        vicini = self._grafo.neighbors(source)
        viciniT = []
        for v in vicini:
            # creo delle tuple (nodo, peso)
            viciniT.append((v,self._grafo[source][v]["weight"]))
        #ordino la lista di tulpe
        viciniT.sort(key = lambda x: x[1], reverse= True)
        return viciniT

    def has_path(self,aeroportoP, aeroportoA):
        conn = nx.node_connected_component(self._grafo, aeroportoP)
        # se il nodo di arrivo è nella componente connessa viene restituito
        # True altrimenti False
        return (aeroportoA in conn)

    def get_path(self,aeroportoP,aeroportoA):
        """
        ricerca di un percorso tra la partenza e l'arriv0
        """
        #METODO 0
        path = nx.dijkstra_path(self._grafo, aeroportoP, aeroportoA, weight= None)
        return path

        #METODO 1
        # lun, path=  nx.single_source_dijkstra(self._grafo, aeroportoP, aeroportoA)

        #METODO 2
        #path = nx.shortest_path(self._grafo, aeroportoP, aeroportoA)

        # creo un dizionario che per ogni nodo mi dica qual è il nodo precedente
        dictOfPredecessors = dict(nx.bfs_predecessors(self._grafo, aeroportoP))
        path = [aeroportoA]
        while path[0] != aeroportoP :
            path.insert(0, dictOfPredecessors[path[0]])
        return path

    def getCamminoOttimo(self,v0,v1,t):
        self._bestCammino = []
        self._bestScore = 0
        parziale = [v0]
        self._ricorsione(parziale,v1,t)
        return self._bestCammino, self._bestScore

    def _ricorsione(self,parziale,v1,t):
        #verifico se parziale è una soluzione valida
        # Questa verifica la devo fare SEMPRE e soprattutto alla fine non faccio la return
        if parziale[-1] == v1:
            if self._costo(parziale) > self._bestScore:
                self._bestCammino = copy.deepcopy(parziale)
                self._bestScore = self._costo(parziale)
        # per tagliare le esplorazioni e non portare a avanti delle esplorazioni che sono più lunghe di t
        if len(parziale) == t+1:
            return
        else:
            for v in self._grafo.neighbors(parziale[-1]):
                if v not in parziale:
                    parziale.append(v)
                    self._ricorsione(parziale,v1,t)
                    parziale.pop()

    def _costo(self,parziale):
        sum = 0
        for i in range(0, len(parziale)-1):
            sum += self._grafo[parziale[i]][parziale[i+1]]["weight"]

        return sum

    def get_numNodi(self):
        return len(self._grafo.nodes)

    def get_numArchi(self):
        return len(self._grafo.edges)

    def get_allNodes(self):
        nodes = list(self._grafo.nodes)
        nodes.sort(key = lambda n: n.IATA_CODE)
        return nodes