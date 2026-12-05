from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QWidget
from qfluentwidgets import TransparentToolButton, LineEdit,PushButton,  PrimaryPushButton, ElevatedCardWidget, SingleDirectionScrollArea, FluentIcon as FIF, TitleLabel, SubtitleLabel, BodyLabel, ProgressRing, ProgressBar

class card(ElevatedCardWidget):
    def __init__(self, heading , subtitle, maximum, value, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("card")

        cardlayout = QVBoxLayout(self)
        cardlayout.setContentsMargins(20,20,20,20)
        cardlayout.setAlignment(Qt.AlignCenter)

        self.cardtitle = TitleLabel(heading)
        self.cardtitle.setAlignment(Qt.AlignCenter)
        self.cardsubtitle = SubtitleLabel(subtitle)
        self.cardsubtitle.setAlignment(Qt.AlignCenter)

        self.progressring = ProgressRing()
        self.progressring.setFixedSize(120,120)
        self.progressring.setStrokeWidth(10)
        self.progressring.setRange(0, maximum)
        self.progressring.setValue(value)
        self.progressring.setTextVisible(True)
        self.progressring.setFormat("%p%")

        cardlayout.addWidget(self.cardtitle)
        cardlayout.addWidget(self.cardsubtitle)
        cardlayout.addWidget(self.progressring, alignment = Qt.AlignCenter)

class timecard(ElevatedCardWidget):
    def __init__(self, project_name, time, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("timecard")

        cardlayout = QVBoxLayout(self)
        cardlayout.setContentsMargins(20,20,20,20)
        cardlayout.setAlignment(Qt.AlignCenter)

        self.cardtitle = TitleLabel("Time spent on ", project_name)
        self.cardtitle.setAlignment(Qt.AlignCenter)

        self.timetext = TitleLabel(time)
        self.timetext.setAlignment(Qt.AlignCenter)

        cardlayout.addWidget(self.cardtitle)
        cardlayout.addWidget(self.timetext)

class gitcard(ElevatedCardWidget):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setObjectName("gitcard")

        gitcardlayout = QVBoxLayout(self)
        gitcardlayout.setContentsMargins(20,20,20,20)
        gitcardlayout.setSpacing(10)

        self.cardtitle = TitleLabel("Git Repo")
        gitcardlayout.addWidget(self.cardtitle)

        self.commitinput = LineEdit(self)
        self.commitinput.setPlaceholderText("Commit message...")
        self.commitinput.setClearButtonEnabled(True)
        gitcardlayout.addWidget(self.commitinput)

        gitbuttons = QHBoxLayout()
        gitbuttons.setSpacing(10)

        self.commitbutton = PushButton(FIF.ACCEPT, "Commit", self)
        self.commitbutton.setToolTip("Commit changes to the repository")
        self.commitbutton.clicked.connect(self.commit)

        self.pushbutton = PrimaryPushButton(FIF.SYNC, "Push", self)
        self.pushbutton.setToolTip("Push changes to repository")
        self.pushbutton.clicked.connect(self.push)

        gitbuttons.addWidget(self.pushbutton)
        gitbuttons.addWidget(self.commitbutton)

        gitcardlayout.addLayout(gitbuttons)

    def commit(self):
        pass
    def push(self):
        pass

class projectpage(QFrame):
    def __init__(self, project_name, parent=None):
        super().__init__(parent)
        self.setObjectName("projectpage")
        self.allprojects=parent

        topbar = QHBoxLayout()
        topbar.setSpacing(10)
        self.backbutton = TransparentToolButton(FIF.RETURN)
        self.backbutton.setToolTip("Back to Projects")
        self.backbutton.clicked.connect(self.back)
        self.title= TitleLabel(project_name)
        topbar.addWidget(self.backbutton)
        topbar.addWidget(self.title)
        topbar.addStretch()
        topbar.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20,20,20,20)
        layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout.addLayout(topbar)

        cardsrow = QHBoxLayout()
        cardsrow.setSpacing(20)
        cardsrow.setAlignment(Qt.AlignVCenter)

        maxgoal = 100 #for now
        currentvalue = 63 #for now
        self.todaysgoal = card(heading = "Today's Goal", subtitle = "Complete today's goals!", value = currentvalue, maximum = maxgoal)
        self.todaysgoal.setFixedSize(260,260)

        self.timewidget = timecard(project_name=project_name, time="02:00:00")
        self.timewidget.setFixedSize(260,260)


        cardsrow.addWidget(self.todaysgoal)
        cardsrow.addWidget(self.timewidget)

        layout.addLayout(cardsrow)

        self.gitwidget = gitcard(parent=self)
        layout.addWidget(self.gitwidget)

    def back(self):
        self.allprojects.showprojects()

    def setprojectname(self, project_name):
        self.setWindowTitle(project_name)
