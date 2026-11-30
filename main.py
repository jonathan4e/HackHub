import sys
from pages import Home, Settings, Projects
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout
from PySide6.QtCore import Qt
from qfluentwidgets import FluentWindow, SubtitleLabel, setFont, NavigationItemPosition
from qfluentwidgets import FluentIcon as FIF



class Window(FluentWindow):
    def __init__(self):
        super().__init__()
        self.home = Home(self)
        self.settings = Settings(self)
        self.projects = Projects(self)
        self.initNavigation()
        self.initWindow()

    def initNavigation(self):
        self.addSubInterface(self.home, FIF.HOME, "Home")
        self.addSubInterface(self.settings, FIF.SETTING, "Settings", NavigationItemPosition.BOTTOM)
        self.addSubInterface(self.projects, FIF.FOLDER, "Projects")

    def initWindow(self):
        self.resize(900,700)
        self.setWindowTitle("HackHub")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    app.exec()
