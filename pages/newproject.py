from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QWidget, QStackedWidget
from qfluentwidgets import TitleLabel, TransparentToolButton, SubtitleLabel, LineEdit, PushButton, PrimaryPushButton, SwitchButton, SingleDirectionScrollArea, FluentIcon as FIF, PrimaryDropDownPushButton

class NewProject(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("NewProject")
        self.allprojects = parent

        tophead = QHBoxLayout()
        tophead.setSpacing(10)

        self.backbutton = TransparentToolButton(FIF.HOME, "Back")
        self.backbutton.clicked.connect(self.back)
        self.title = TitleLabel("New Project")

        tophead.addWidget(self.backbutton, alignment = Qt.AlignLeft)
        tophead.addWidget(self.title, alignment = Qt.AlignVCenter)
        tophead.addStretch()

        layout2 = QVBoxLayout(self)
        layout2.setContentsMargins(20,20,20,20)
        layout2.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout2.addLayout(tophead)

        self.label1 = SubtitleLabel("Enter your Project Name : ")
        self.label1.setContentsMargins(0,10,0,10)
        self.projname = LineEdit()
        self.projname.setPlaceholderText("Aura Project")
        self.projname.setClearButtonEnabled(True)

        layout2.addWidget(self.label1)
        layout2.addWidget(self.projname)

    def back(self):
        self.allprojects.showprojects()


