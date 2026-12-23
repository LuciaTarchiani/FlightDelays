import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Template application using MVC and DAO"
        self._page.window_width = 1000
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None
        # graphical elements
        self._title = None
        self.compagnieMin = None
        self.analizza = None
        self.txt_result = None
        self.txt_container = None

    def load_interface(self):
        # title
        self._title = ft.Text("Aereoporti", color="blue", size=24)
        self._page.controls.append(self._title)

        #row1
        self.compagnieMin = ft.TextField(label="Numero compagnie min",  hint_text= "inserisci il numero minimo di compagnie")
        self.analizza = ft.ElevatedButton(text="Analizza", on_click=self._controller.handle_analizza)
        row1 = ft.Row([
            ft.Container(None,width = 250),
            ft.Container(self.compagnieMin,width =250),
            ft.Container(self.analizza,width = 250),
        ft.Container(None,width = 250)],alignment=ft.MainAxisAlignment.CENTER)


        #row2
        self._ddAeroportoP = ft.Dropdown(label = "Areoporto Pertenza")
        self._btnAeroportiConnessi = ft.ElevatedButton(text= "Areoporti Connessi", on_click=self._controller.handle_connessi)
        self._ddAeroportoA = ft.Dropdown(label="Aeroporto Arrivo")
        self._btnTestConnessione = ft.ElevatedButton(text="Test connessione",
                                                     on_click=self._controller.handle_test_connessione)
        row2 = ft.Row([
            ft.Container(self._ddAeroportoP, width=250),
            ft.Container(self._btnAeroportiConnessi, width=150),
        ft.Container(self._ddAeroportoA, width=250),
        ft.Container(self._btnTestConnessione, width=150)], alignment=ft.MainAxisAlignment.CENTER)

        #row3
        self._txtInNTratteMax = ft.TextField(label="Numero tratte massimo")
        self._btnCercaItinerario = ft.ElevatedButton(text = "Cerca Itinerario", on_click=self._controller.handle_cerca)
        row3 = ft.Row([
            ft.Container(None, width=250),
            ft.Container(self._txtInNTratteMax, width=250),
            ft.Container(self._btnCercaItinerario, width=250),
        ft.Container(None,width = 250)], alignment=ft.MainAxisAlignment.CENTER)

        # List View where the reply is printed
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        #self._page.controls.append(self.txt_result)
        self._page.add(row1, row2, row3, self.txt_result)
        self._page.update()




    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()
