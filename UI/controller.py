import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model



    def handle_analizza(self, e):
        num = self._view.compagnieMin.value

        if num is None or num == "":
            self._view.create_alert("Inserire il numero di comapagnie min")
            return

        try:
            numInt = int(num)
        except ValueError:
            self._view.txt_result.controls.append(ft.Text("il valore inserito deve essere numerico", color = "red"))
            self._view.update_page()
            return

        self._model.buildGraph(numInt)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo creato correttamente", color = "green"))
        self._view.txt_result.controls.append(
            ft.Text(f"il grafo coniente {self._model.get_numNodi()} nodi e {self._model.get_numArchi()}"))
        self._view.update_page()


    def handle_connessi(self,e):
        pass

    def handle_cerca(self,e):
        pass

