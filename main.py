from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout
from PySide6.QtCore import Qt
from qfluentwidgets import FluentWindow, SubtitleLabel, setFont
from qfluentwidgets import FluentIcon as FIF
import sys

class Widget(QFrame):
    def __init__(self, text: str, parent=None):
        super().__init__(parent=parent)
        self.label = SubtitleLabel(text, self)
        self.hBoxLayout = QHBoxLayout(self)

        setFont(self.label, 24)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hBoxLayout.addWidget(self.label, 1, Qt.AlignCenter)
        self.setObjectName(text.replace(' ', '-'))

class Window(FluentWindow):
    def __init__(self):
        super().__init__()
        self.home = Widget("Home", self)
        self.initNavigation()
        self.initWindow()

    def initNavigation(self):
        self.addSubInterface(self.home, FIF.HOME, "Home")

    def initWindow(self):
        self.setWindowTitle("HackHub")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    app.exec()
