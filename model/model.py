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




