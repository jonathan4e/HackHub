from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QWidget, QStackedWidget
from qfluentwidgets import TitleLabel, TransparentToolButton, BodyLabel, LineEdit, PushButton, PrimaryPushButton, SwitchButton, SingleDirectionScrollArea, FluentIcon as FIF, PrimaryDropDownPushButton

class NewProject(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("NewProject")
        self.allprojects = parent

        tophead = QHBoxLayout()
        tophead.setSpacing(10)

        self.backbutton = TransparentToolButton(FIF.RETURN, "Back")
        self.backbutton.clicked.connect(self.back)
        self.title = TitleLabel("New Project")

        tophead.addWidget(self.backbutton, alignment = Qt.AlignLeft)
        tophead.addWidget(self.title, alignment = Qt.AlignVCenter)
        tophead.addStretch()

        layout2 = QVBoxLayout(self)
        layout2.setContentsMargins(20,20,20,20)
        layout2.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout2.addLayout(tophead)

        self.scrollarea = SingleDirectionScrollArea()
        self.scrollarea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollarea.setWidgetResizable(True)
        self.scrollarea.setFrameShape(QFrame.NoFrame)
        self.scrollarea.setStyleSheet("QFrame{background: transparent; border:none;}")

        self.scrollwidget = QWidget()
        self.scrollwidget.setStyleSheet("QWidget{background: transparent;}")
        formlayout = QVBoxLayout(self.scrollwidget)
        formlayout.setContentsMargins(0,8,8,8)
        formlayout.setSpacing(10)
        formlayout.setAlignment(Qt.AlignTop)

        row1 = QHBoxLayout()
        self.label1 = BodyLabel("Enter yout project name:")
        self.label1.setContentsMargins(0,10,0,10)
        self.projname = LineEdit()
        self.projname.setPlaceholderText("a cool project")
        self.projname.setClearButtonEnabled(True)
        row1.addWidget(self.label1)
        row1.addWidget(self.projname)
        formlayout.addLayout(row1)
        self.scrollarea.setWidget(self.scrollwidget)
        layout2.addWidget(self.scrollarea)

    def back(self):
        self.allprojects.showprojects()
