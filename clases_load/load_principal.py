from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic
from clases_load.load_recta import load_recta
from clases_load.load_pendiente import load_pendiente

class load_principal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("ui/menu_principal.ui", self)

        self.actionrecta.triggered.connect(self.abrir_recta)
        self.actionpendiente.triggered.connect(self.abrir_pendiente)
    
    def abrir_recta(self):
        self.ventana_recta = load_recta()
        self.ventana_recta.show()

    def abrir_pendiente(self):
        self.ventana_pendiente = load_pendiente()
        self.ventana_pendiente.show()