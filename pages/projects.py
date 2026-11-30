#page inspo from my previous project discosmith - https://github.com/jonathan4e/Discosmith

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QStackedWidget, QWidget
from qfluentwidgets import setFont, TitleLabel, FluentIcon as FIF, PrimaryPushButton

class Projects(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("Projects")
        self.layout1 = QVBoxLayout(self)
        self.stacked_widget = QStackedWidget(self)
        self.layout1.addWidget(self.stacked_widget)
        self.layout1.setContentsMargins(0,0,0,0)

        self.projecthome = QWidget()
        layout2 = QVBoxLayout(self.projecthome)

        self.title = TitleLabel("Projects")
        self.button = PrimaryPushButton(FIF.ADD, "New Project")
        layout2.addWidget(self.title)
        layout2.addWidget(self.button, alignment=Qt.AlignRight)


        self.stacked_widget.addWidget(self.projecthome)