#page inspo from my previous project discosmith - https://github.com/jonathan4e/Discosmith


from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QStackedWidget, QWidget
from qfluentwidgets import setFont, TitleLabel, FluentIcon as FIF, PrimaryPushButton, SingleDirectionScrollArea, CardWidget
from pages.newproject import NewProject

class projectslist(CardWidget):
    def __init__(self, project_name, parent_maker, parent=None):
        super().__init__(parent)
        self.setObjectName("projectslist")
        self.project_name = project_name
        self.parent_maker = parent_maker
        self.hlayout = QHBoxLayout(self)
        self.vlayout = QVBoxLayout(self)


class Projects(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("Projects")
        self.layout1 = QVBoxLayout(self)
        self.stacked_widget = QStackedWidget(self)
        self.layout1.addWidget(self.stacked_widget)
        self.layout1.setContentsMargins(0,0,0,0)
        self.layout1.setSpacing(0)

        self.projecthome = QWidget()
        layout2 = QVBoxLayout(self.projecthome)
        layout2.addItem(TitleLabel("Project Name"))
        layout2.setContentsMargins(20,20,20,20)

        self.title = TitleLabel("Project Name")
        self.title.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.button = PrimaryPushButton(FIF.ADD, "New Project")
        self.button.clicked.connect(self.newproject)
        layout2.addWidget(self.title)
        layout2.addWidget(self.button, alignment=Qt.AlignRight)

        self.scrollarea = SingleDirectionScrollArea(orient=Qt.Vertical, parent=self)
        self.scrollarea.setWidgetResizable(True)
        self.scrollarea.setFrameShape(QFrame.NoFrame)
        self.scrollarea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollarea.setStyleSheet("QScrollArea{background: transparent; border: none;}")

        self.scrollwidget = QWidget()
        self.scrollwidget.setStyleSheet("QWidget{background: transparent}")

        self.scrolllayout = QVBoxLayout(self.scrollwidget)
        self.scrolllayout.setContentsMargins(0,0,0,0)
        self.scrolllayout.setSpacing(10)
        self.scrolllayout.setAlignment(Qt.AlignTop)
        self.scrollarea.setWidget(self.scrollwidget)

        layout2.addWidget(self.scrollarea)

        self.newprojectpage = NewProject(self)
        self.stacked_widget.addWidget(self.projecthome)
        self.stacked_widget.addWidget(self.newprojectpage)

    def newproject(self):
        self.stacked_widget.setCurrentWidget(self.newprojectpage)


    def showprojects(self):
        self.stacked_widget.setCurrentWidget(self.projecthome)