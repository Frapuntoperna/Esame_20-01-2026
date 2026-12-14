import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        #print(f"Artisti: {self._artists_list}")

    def load_artists_with_min_albums(self, min_albums):
        dao = DAO()
        lista_artisti_numero_album = dao.get_artisti_numero_album()
        self.risultato = []
        for row in lista_artisti_numero_album:
            if row[1]>=int(min_albums):
                self.risultato.append(row[0])

        return self.risultato

    def build_graph(self):
        dao = DAO()

        print('model')

        lista_artisti_buoni = self.risultato
        print(lista_artisti_buoni)
        lista_artisti_peso = dao.get_artisti_per_grafo()

        self._graph.clear()

        for row in lista_artisti_peso:
            if row[0] in lista_artisti_buoni and row[1] in lista_artisti_buoni:
                self._graph.add_edge(row[0], row[1], weight=row[2])
        print('dhdj')
        print(self._graph)

        numero_nodi = self._graph.number_of_nodes()
        numero_archi = self._graph.number_of_edges()

        return numero_nodi, numero_archi