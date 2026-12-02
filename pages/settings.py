from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout
from qfluentwidgets import SubtitleLabel, setFont, BodyLabel

class Settings(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Settings")
        self.label = SubtitleLabel("Settings", self)
        setFont(self.label, 24)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.hBoxLayout = QHBoxLayout()
        self.hBoxLayout.addWidget(self.label)