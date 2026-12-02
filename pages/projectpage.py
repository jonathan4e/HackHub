from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QWidget
from qfluentwidgets import TransparentToolButton, PrimaryPushButton, SingleDirectionScrollArea, FluentIcon as FIF, TitleLabel, SubtitleLabel, BodyLabel, ProgressRing, ProgressBar

class projectpage(QFrame):
    def __init__(self, project_name, parent=None):
        super().__init__(parent)
        self.setObjectName("projectpage")
        self.allprojects=parent

        topbar = QHBoxLayout()
        topbar.setSpacing(10)
        self.backbutton = TransparentToolButton(FIF.RETURN, "Back")
        self.backbutton.clicked.connect(self.back)
        self.title= TitleLabel(project_name)
        topbar.addWidget(self.backbutton)
        topbar.addWidget(self.title)
        topbar.addStretch()
        topbar.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        self.setLayout(topbar)

    def back(self):
        self.allprojects.showprojects()
