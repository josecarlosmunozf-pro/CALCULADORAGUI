from PyQt5 import QtWidgets,uic
from load.load_ventana_calculadora import VentanaCalculadora
 
class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/menu_principal.ui",self)
        self.showMaximized()
 
        self.actionsalir.triggered.connect(self.salir)
        self.actioncalculadora.triggered.connect(self.ingresarCalculadora)
 
    def ingresarCalculadora(self):
        vc = VentanaCalculadora()
        vc.exec()
 
    def salir(self):
        self.close()
 