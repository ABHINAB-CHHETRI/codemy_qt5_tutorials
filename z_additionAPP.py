import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
class HomeWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        # Set window properties
        self.setWindowTitle("ADDITION PROGRAM")
        self.setGeometry(100,100,300,400)# x, y , height , width

        # Create a layout
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Create a label to display click count
        self.label = QLabel("Button clicks: 0", self)
        self.layout.addWidget(self.label)

        #Create a button
        self.button = QPushButton("Click Me!", self)
        self.button.setToolTip("Click this button to count clicks")
        self.layout.addWidget(self.button)
        
        # initilize counter variable
        self.click_count=0

        # Connect button click to function
        self.button.clicked.connect(self.on_button_click)
    def on_button_click(self):
        self.click_count += 1
        self.label.setText(f"Button clicks: {self.click_count}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    home = HomeWindow()
    home.show()
    sys.exit(app.exec_())