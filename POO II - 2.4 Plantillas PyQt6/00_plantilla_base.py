# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout, QButtonGroup)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(400, 600)

contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

# ================================================
lbl_titulo = QLabel("Sistema de Registro de Personas")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()

txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_celular = QLineEdit()
txt_direccion = QTextEdit()

txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(80)

cbx_estado_civil = QComboBox()
cbx_estado_civil.addItems([
    "Casado", "Soltero", "Viudo", "Divorciado", "Unión Libre"
])

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")

grupo_genero = QButtonGroup()
grupo_genero.addButton(rb_masculino)
grupo_genero.addButton(rb_femenino)

fila_genero = QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

chk_terminos = QCheckBox("Acepto los términos y condiciones")

btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
btn_revisar = QPushButton("Revisar")
btn_agregar = QPushButton("Agregar a la tabla")


tabla = QTableWidget(0, 7)
tabla.setHorizontalHeaderLabels([
    "Nombre",
    "Apellido",
    "Cedula",
    "Celular",
    "Direccion",
    "Genero",
    "Estado Civil"
])

def guardar():
    print(txt_nombre.text())
    print(txt_apellido.text())
    print(txt_cedula.text())
    print(txt_celular.text())
    print(txt_direccion.toPlainText())
    print(cbx_estado_civil.currentText())

    if rb_masculino.isChecked():
        print("Masculino")
    elif rb_femenino.isChecked():
        print("Femenino")

    print(chk_terminos.isChecked())

btn_guardar.clicked.connect(guardar)

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()

    cbx_estado_civil.setCurrentIndex(-1)

    grupo_genero.setExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    grupo_genero.setExclusive(True)

    chk_terminos.setChecked(False)

btn_limpiar.clicked.connect(limpiar)

def revisar():
    if txt_cedula.text() == "":
        QMessageBox.warning(
            ventana,
            "Advertencia",
            "Ingrese la cédula"
        )
        return

    QMessageBox.information(
        ventana,
        "Correcto",
        "Cédula ingresada"
    )

    if rb_masculino.isChecked():
        print("Masculino")
    elif rb_femenino.isChecked():
        print("Femenino")

    if chk_terminos.isChecked():
        print("Acepto los términos")
    else:
        print("No acepta los términos")

btn_revisar.clicked.connect(revisar)

def agregar():
    if txt_nombre.text() == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese el nombre")
        return

    if txt_cedula.text() == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese la cédula")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)

    tabla.setItem(fila, 0, QTableWidgetItem(txt_nombre.text()))
    tabla.setItem(fila, 1, QTableWidgetItem(txt_apellido.text()))
    tabla.setItem(fila, 2, QTableWidgetItem(txt_cedula.text()))
    tabla.setItem(fila, 3, QTableWidgetItem(txt_celular.text()))
    tabla.setItem(fila, 4, QTableWidgetItem(txt_direccion.toPlainText()))

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    tabla.setItem(fila, 5, QTableWidgetItem(genero))
    tabla.setItem(fila, 6, QTableWidgetItem(cbx_estado_civil.currentText()))

    limpiar()

btn_agregar.clicked.connect(agregar)


formulario.addRow(QLabel("Nombres:"), txt_nombre)
formulario.addRow(QLabel("Apellidos:"), txt_apellido)
formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Celular:"), txt_celular)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Estado Civil:"), cbx_estado_civil)
formulario.addRow(QLabel("Género:"), fila_genero)
formulario.addRow(chk_terminos)
formulario.addRow(btn_revisar)

columna.addLayout(formulario)


fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)

columna.addLayout(fila_botones)

columna.addWidget(btn_agregar)
columna.addWidget(tabla)


# ================================================
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
