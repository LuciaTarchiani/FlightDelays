import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

        self._aeroportoP = None
        self._aeroportoA = None

    def handle_analizza(self, e):
        num = self._view.compagnieMin.value

        if num is None or num == "":
            self._view.create_alert("Inserire il numero di comapagnie min")
            return

        try:
            numInt = int(num)
        except ValueError:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("il valore inserito deve essere numerico", color = "red"))
            self._view.update_page()
            return

        if numInt < 0:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("il valore inserito deve essere un intero positivo", color="red"))
            self._view.update_page()
            return

        self._model.buildGraph(numInt)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo creato correttamente", color = "green"))
        self._view.txt_result.controls.append(
            ft.Text(f"il grafo coniente {self._model.get_numNodi()} nodi e {self._model.get_numArchi()} archi"))
        self._view.update_page()


        # dopo aver creato il grafo posso andare a riempire i dropdown
        allNodes = self._model.get_allNodes()
        self.fillDropDown(allNodes)
        self._view.update_page()

    def fillDropDown(self, allNodes):
        for n in allNodes:
            self._view._ddAeroportoP.options.append(
                ft.dropdown.Option(key= n.IATA_CODE, data = n, on_click= self.read_DD_Partenza)
            )
            self._view._ddAeroportoA.options.append(
                ft.dropdown.Option(key= n.IATA_CODE, data=n, on_click=self.read_DD_Arrivo)
            )
    def read_DD_Partenza(self,e):
        if e.control.data is None:
            self._aeroportoP = None
        else:
            self._aeroportoP = e.control.data
            print(f"Hai selezionato come aeroporto di partenza {self._aeroportoP}")

    def read_DD_Arrivo(self,e):
        if e.control.data is None:
            self._aeroportoA = None
        else:
            self._aeroportoA = e.control.data
            print(f"Hai selezionato come aeroporto di arrivo {self._aeroportoA}")

    # alla pressione del pulsante Aereoporti Connessi stampare l'elenco degli areoporti adiacenti a quello selezionato (areoporto di partenza),
    # in ordine decrescete di numero totali di voli. Devo quindi solo prendere i neibohoors
    def handle_connessi(self,e):
        if self._aeroportoP is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("Scegliere l'aereoporto di partenza", color = "red")
            )
            self._view.update_page()
            return

        #viciniT è una lista di tuple
        viciniT= self._model.getViciniOrdinati(self._aeroportoP)
        self._view.txt_result.controls.clear()
        for v in viciniT:
            self._view.txt_result.controls.append(
                ft.Text(f"{v[0]} - peso {v[1]}")
            )
        self._view.update_page()


    def handle_test_connessione(self,e):
        if self._aeroportoP is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("Scegliere l'aereoporto di partenza", color = "red")
            )
            self._view.update_page()
            return
        if self._aeroportoA is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("Scegliere l'aereoporto di arrivo", color = "red")
            )
            self._view.update_page()
            return

        presente = self._model.has_path(self._aeroportoP, self._aeroportoA)
        if presente == False:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text(f"L'areoporto {self._aeroportoP} non è connesso all'areoporto di {self._aeroportoA}", color="orange")
            )
            self._view.update_page()
            return

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"L'areoporto {self._aeroportoP} è connesso all'areoporto di {self._aeroportoA}", color = "green"))
        path = self._model.get_path(self._aeroportoP, self._aeroportoA)
        self._view.txt_result.controls.append(ft.Text(
            f"ecco un percorso tra i due areoporti.", color="green"))
        for a in path:
            self._view.txt_result.controls.append(
                ft.Text(a)
            )
        self._view.update_page()

    def handle_cerca(self,e):

        t = self._view._txtInNTratteMax.value
        try:
            tInt = int(t)
        except ValueError:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("il valore di t deve essere un intero positivo"))
            self._view.update_page()
            return

        path,score = self._model.getCamminoOttimo(self._aeroportoP,self._aeroportoA, tInt)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"cammino tra {self._aeroportoP} e {self._aeroportoA} trovato con peso {score} e contiene i seguenti nodi"))
        for p in path:
            self._view.txt_result.controls.append(
                ft.Text(p))
        self._view.update_page()




