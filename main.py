import sys
from PyQt5.QtWidgets import QApplication
from clases_load.load_principal import load_principal

def main():
    app = QApplication(sys.argv)
    ventana_principal = load_principal()
    ventana_principal.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

