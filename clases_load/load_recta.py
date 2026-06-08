import sys
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ejer1 import recta

class load_recta(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("ui/recta.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_pendiente)
    
    def calcular_pendiente(self):
        x1 = float(self.txt_x1.text())
        y1 = float(self.txt_y1.text())
        x2 = float(self.txt_x2.text())
        y2 = float(self.txt_y2.text())
        
        r = recta(x1, y1, x2, y2)
        r.pendiente()
        
        self.lbl_resultado.setText(f"Pendiente: {r.r}")