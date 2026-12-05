#page inspo from my previous project discosmith - https://github.com/jonathan4e/Discosmith

import os
import shutil
from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QStackedWidget, QWidget
from qfluentwidgets import setFont, RoundMenu,Action, QColor,MessageBox, CaptionLabel, TitleLabel, FluentIcon as FIF, PrimaryPushButton, SingleDirectionScrollArea, CardWidget, TransparentToolButton, BodyLabel
from pages.newproject import NewProject
from pages.projectpage import projectpage

class projectslist(CardWidget):
    def __init__(self, project_name, parent_maker, project_folder, parent=None):
        super().__init__(parent)
        self.setObjectName("projectslist")
        self.project_name = project_name
        self.parent_maker = parent_maker
        self.project_folder = project_folder
        self.hlayout = QHBoxLayout(self)
        self.vlayout = QVBoxLayout()

        self.projectlogo = TransparentToolButton(FIF.ROBOT, self)
        self.projectlogo.setFixedSize(48,48)
        self.projectlogo.setIconSize(QSize(28,28))

        self.projecttitle = BodyLabel(project_name, self)
        self.projectpath = CaptionLabel(f"{self.project_folder}", self)

        self.vlayout.setContentsMargins(0,0,0,0)
        self.vlayout.addSpacing(2)
        self.vlayout.addWidget(self.projecttitle,0, Qt.AlignVCenter)
        self.vlayout.addWidget(self.projectpath,0 , Qt.AlignVCenter)

        self.open = PrimaryPushButton("Open", self)
        self.open.clicked.connect(self.openproject)

        self.more = TransparentToolButton(FIF.MORE, self)
        self.more.setFixedSize(32,32)

        self.menu = RoundMenu(parent=self.more)
        deleteicon = FIF.DELETE.icon(color=QColor(255,77,79))
        self.deleteaction = Action(deleteicon, "Delete", self, triggered=self.delete)
        self.menu.addAction(self.deleteaction)
        self.more.clicked.connect(lambda: self.menu.exec(self.more.mapToGlobal(self.more.rect().bottomLeft())))

        self.hlayout.setContentsMargins(15,12,5,12)
        self.hlayout.setSpacing(15)
        self.hlayout.addWidget(self.projectlogo, 0 , Qt.AlignVCenter)
        self.hlayout.addLayout(self.vlayout)
        self.hlayout.addStretch(1)
        self.hlayout.addWidget(self.open,0, Qt.AlignRight | Qt.AlignVCenter)
        self.hlayout.addWidget(self.more,0,Qt.AlignRight | Qt.AlignVCenter)

    def openproject(self):
        self.parent_maker.openproject(self.project_name)

    def delete(self):
        deleteconfirmation = MessageBox("Discard Project", f"Are you sure you want to discard {self.project_name}? ", self.parent_maker.window())
        deleteconfirmation.yesButton.setText("Yes, Discard")
        deleteconfirmation.cancelButton.setText("Cancel")

        if deleteconfirmation.exec():

            projectpath = os.path.join(self.parent_maker.root, self.project_name)
            shutil.rmtree(projectpath)

        self.parent_maker.showprojects()


class Projects(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("Projects")
        self.layout1 = QVBoxLayout(self)
        self.root = os.path.abspath(os.getcwd())
        self.stacked_widget = QStackedWidget(self)
        self.layout1.addWidget(self.stacked_widget)
        self.layout1.setContentsMargins(0,0,0,0)
        self.layout1.setSpacing(0)

        self.projecthome = QWidget()
        layout2 = QVBoxLayout(self.projecthome)
        layout2.setContentsMargins(20,20,20,20)

        self.title = TitleLabel("Projects")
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

        self.projectpage = projectpage(self)
        self.stacked_widget.addWidget(self.projectpage)

        self.loadprojectsincardwidget()

    def newproject(self):
        self.stacked_widget.setCurrentWidget(self.newprojectpage)

    def showprojects(self):
        self.stacked_widget.setCurrentWidget(self.projecthome)

    def loadprojectsincardwidget(self):
        os.chdir(self.root)
        ignored = {"__pycache__", ".git", ".idea", ".vscode", ".venv", ".github", "pages"}

        for item in os.listdir(self.root):
            itempath = os.path.join(self.root, item)
            if os.path.isdir(itempath) and item not in ignored:
                card = projectslist(item, self, self.scrollwidget)
                self.scrolllayout.addWidget(card)

    def openproject(self, project_name):
        self.projectpage.setprojectname(project_name)
        self.stacked_widget.setCurrentWidget(self.projectpage)
