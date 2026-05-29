# main.py

import sys
from PySide6.QtWidgets import QApplication, QWidget,QHBoxLayout,QVBoxLayout
from PySide6.QtGui import  QFont,QTextCharFormat


class MyLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.make_layout()
        self.setWindowTitle("My Notepad")
        self.resize(800, 600)
        self.make_layout()
        
        
    def make_layout(self):
        self.main_layout=QHBoxLayout()
        self.left_layout=QVBoxLayout()
        self.right_layout=QVBoxLayout()
        self.main_layout.addLayout(self.left_layout,1)
        self.main_layout.addLayout(self.right_layout,1)
        
def main():
    app = QApplication(sys.argv)

    window = MyLogin()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()