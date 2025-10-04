import PyQt5.QtWidgets as qtw
import PyQt5.QtGui as qtg

class HomeWindow(qtw.QWidget):
    def __init__(self):
        super().__init__()
        # Set title
        self.setWindowTitle("Hello World")

        # Set layout
        self.setLayout(qtw.QVBoxLayout())

        # Create a label
        self.mylabel = qtw.QLabel("Hello World")
        self.mylabel.setFont(qtg.QFont("Helvetica", 30))
        self.layout().addWidget(self.mylabel)

        # Add entry box
        self.name_field = qtw.QLineEdit()
        self.name_field.setObjectName("name_field")
        self.layout().addWidget(self.name_field)

        # Add button
        self.button = qtw.QPushButton("Press Me", clicked=self.press_it)
        self.button.setObjectName("button")
        self.layout().addWidget(self.button)

        # Show window
        self.show()

    def press_it(self):
        self.mylabel.setText(f"Hello {self.name_field.text()}")

app = qtw.QApplication([])
home = HomeWindow()
app.exec_()