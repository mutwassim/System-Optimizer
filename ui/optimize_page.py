from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QGraphicsDropShadowEffect
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QColor
from .theme import Theme
from .widgets import ModernButton
from core.optimizer import OptimizerWorker

class OptimizePage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(40)

        # Title
        title = QLabel("GAME BOOSTER")
        title.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-size: 32px; font-weight: bold;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Big Circle Gauge Container
        self.circle_container = QFrame()
        self.circle_container.setFixedSize(300, 300)
        self.circle_container.setStyleSheet(f"""
            QFrame {{
                background-color: {Theme.SURFACE};
                border: 4px solid {Theme.PRIMARY};
                border-radius: 150px;
            }}
        """)
        
        # Shadow effect
        shadow = QGraphicsDropShadowEffect(self.circle_container)
        shadow.setBlurRadius(50)
        shadow.setColor(QColor(Theme.PRIMARY))
        self.circle_container.setGraphicsEffect(shadow)
        
        circle_layout = QVBoxLayout(self.circle_container)
        circle_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.status_label = QLabel("BOOST")
        self.status_label.setStyleSheet(f"color: {Theme.PRIMARY}; font-size: 48px; font-weight: bold; border: none;")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        circle_layout.addWidget(self.status_label)
        
        self.sub_status = QLabel("Ready")
        self.sub_status.setStyleSheet(f"color: {Theme.TEXT_SECONDARY}; font-size: 16px; border: none;")
        self.sub_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        circle_layout.addWidget(self.sub_status)

        layout.addWidget(self.circle_container, alignment=Qt.AlignmentFlag.AlignCenter)

        # Button
        self.boost_btn = ModernButton("OPTIMIZE NOW")
        self.boost_btn.setFixedSize(200, 50)
        self.boost_btn.clicked.connect(self.start_boost)
        layout.addWidget(self.boost_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def start_boost(self):
        self.boost_btn.setEnabled(False)
        self.status_label.setText("0%")
        
        self.worker = OptimizerWorker()
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.start()

    def update_progress(self, msg, percent):
        self.status_label.setText(f"{percent}%")
        self.sub_status.setText(msg)

    def on_finished(self):
        self.status_label.setText("BOOSTED")
        self.sub_status.setText("System Optimized")
        self.boost_btn.setEnabled(True)
        self.boost_btn.setText("OPTIMIZE AGAIN")
