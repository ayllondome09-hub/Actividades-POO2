import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLabel, QLineEdit, QTextEdit, QPushButton, QComboBox,
    QCheckBox, QRadioButton, QButtonGroup, QMessageBox, QTableWidget,
    QTableWidgetItem
)

app = QApplication(sys.argv)

ventana = QMainWindow()
ventana.setWindowTitle("Registro de Socios")
ventana.resize(750, 650)

contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Ahorros", "Corriente"])

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")

grupo_genero = QButtonGroup()
grupo_genero.addButton(rb_masculino)
grupo_genero.addButton(rb_femenino)

l_horizontal_genero = QHBoxLayout()
l_horizontal_genero.addWidget(rb_masculino)
l_horizontal_genero.addWidget(rb_femenino)

chk_terminos = QCheckBox("Acepto los términos y condiciones")

formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cbx_tipo_cuenta)
formulario.addRow("Género:", l_horizontal_genero)
formulario.addRow(chk_terminos)

columna.addLayout(formulario)

btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")

l_horizontal_botones = QHBoxLayout()
l_horizontal_botones.addWidget(btn_guardar)
l_horizontal_botones.addWidget(btn_limpiar)

columna.addLayout(l_horizontal_botones)

tabla = QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels([
    "Cédula",
    "Nombre",
    "Tipo de cuenta",
    "Género",
    "Dirección"
])

columna.addWidget(tabla)

def guardar_socio():
    if txt_cedula.text() == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese la cédula")
        return

    if txt_nombre.text() == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese el nombre")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    tabla.setItem(fila, 0, QTableWidgetItem(txt_cedula.text()))
    tabla.setItem(fila, 1, QTableWidgetItem(txt_nombre.text()))
    tabla.setItem(fila, 2, QTableWidgetItem(cbx_tipo_cuenta.currentText()))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(txt_direccion.toPlainText()))

    limpiar_formulario()

def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)

    grupo_genero.setExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    grupo_genero.setExclusive(True)

    chk_terminos.setChecked(False)

btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())