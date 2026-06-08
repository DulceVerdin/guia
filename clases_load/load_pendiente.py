import sys
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ejer2 import pendiente

class load_pendiente(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("ui/pendiente.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_pendiente)
    
    def calcular_pendiente(self):
        x1 = float(self.txt_x1.text())
        y1 = float(self.txt_y1.text())
        x2 = float(self.txt_x2.text())
        y2 = float(self.txt_y2.text())
        
        p = pendiente(x1, y1, x2, y2)
        p.calcular()
        
        self.lbl_resultado.setText(f"Pendiente: {p.r}")
