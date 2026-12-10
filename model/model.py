import networkx as nx
from networkx.algorithms.shortest_paths.generic import single_source_all_shortest_paths, all_pairs_all_shortest_paths
from networkx.algorithms.shortest_paths.unweighted import single_source_shortest_path

from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.dizionario_magazzini = DAO.get_magazzino()
        self.lista_magazzini_interessati = []
        self.G = nx.Graph()
        self.listaCammini = []
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        self.lista_magazzini_interessati = DAO.get_magazzini_interessati(year)
        for id1,id2,distanza,tipo in self.lista_magazzini_interessati:
            nodo1 = self.dizionario_magazzini[id1]
            nodo2 = self.dizionario_magazzini[id2]
            if(tipo=="autostrada"):
                peso = distanza
            elif(tipo=="statale"):
                peso = float(distanza) * 1.5
            elif(tipo=="sterrata"):
                peso = float(distanza) * 2

            self.G.add_edge(nodo1,nodo2, weight = peso)


    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        min = 100000000000000
        max = 0
        for n1,n2,peso in self.G.edges(data="weight"):
            if peso < min:
                min = peso
            elif peso > max:
                max = peso

        return min,max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for n1,n2,peso in self.G.edges(data="weight"):
            if peso <soglia:
                minori +=1
            elif peso > soglia:
                maggiori +=1

        return minori,maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO


    def cammino_minimo_1(self,soglia):
        sottografo = nx.Graph()
        miglior_cammino = []
        peso_minimo = float('inf')
        peso_tratte = []

        for n1,n2, peso in self.G.edges(data="weight"):
            peso = float(peso)
            if peso > float(soglia):
                sottografo.add_edge(n1,n2, weight = peso)

        percorsi = dict(nx.shortest_path(sottografo, weight="weight"))
        for source,target in percorsi.items():
            for target1,percorso in target.items():

                if len(percorso) >=3 and source.id < target1.id:
                    costo = nx.path_weight(sottografo,percorso, weight = "weight")

                    if costo < peso_minimo:
                        peso_minimo = costo
                        miglior_cammino = percorso

        for i in range(len(miglior_cammino)-1):
            n1 = miglior_cammino[i]
            n2 = miglior_cammino[i+1]
            peso_tratte.append(self.G[n1][n2]['weight'])
        return miglior_cammino, peso_tratte






    def cammino_minimo_2(self,soglia):
        self.diz = {}
        peso_tratte = []

        for n in self.G.nodes():
            self.diz[n] = []

        for n1,n2,peso in self.G.edges(data ="weight"):
            peso = float(peso)
            if peso > float(soglia):
                self.diz[n1].append((n2,peso))
                self.diz[n2].append((n1, peso))

        self.miglior_cammino = []
        self.peso_minimo = float('inf')

        for n in self.G.nodes():
            parziale = [n]
            self.ricorsione(parziale, 0.0)


        for i in range(len(self.miglior_cammino)-1):
            n1 = self.miglior_cammino[i]
            n2 = self.miglior_cammino[i+1]
            peso_tratte.append(self.G[n1][n2]['weight'])

        return self.miglior_cammino, peso_tratte


    def ricorsione(self,parziale, costo_corrente):
        if len(parziale) >=3:
            if costo_corrente < self.peso_minimo:
                self.peso_minimo = costo_corrente
                self.miglior_cammino = list(parziale)

        if costo_corrente > self.peso_minimo:
            return

        n = parziale[-1]
        lista_vicini = self.diz[n]

        for e in lista_vicini:
            vicino = e[0]
            peso = e[1]

            if vicino not in parziale:
                parziale.append(vicino)
                self.ricorsione(parziale, costo_corrente + peso)
                parziale.pop()



