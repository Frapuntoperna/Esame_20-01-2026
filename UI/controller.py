import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        numero_album_minimo = int(self._view.txtNumAlbumMin.value)
        self._model.load_artists_with_min_albums(int(numero_album_minimo))

        artisti, archi = self._model.build_graph()
        print('controller artisti')
        self._view.txt_result.controls.append(ft.Text(str(f'Grafo creato: {artisti} nodi (artisti), {archi} archi')))

    def handle_connected_artists(self, e):
        ...




