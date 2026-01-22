from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout, QGraphicsDropShadowEffect
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtGui import QColor
from .theme import Theme
from .widgets import ModernButton
from .graph_widget import GraphWidget
from core.system_info import SystemInfo

class Dashboard(QWidget):
    scan_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.system_info = SystemInfo()
        self.setup_ui()
        self.start_monitoring()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(30)

        # Header with Greeting
        header = QHBoxLayout()
        title = QLabel("COMMAND CENTER")
        title.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-size: 32px; font-weight: 900; letter-spacing: 2px;")
        
        subtitle = QLabel("  |  SYSTEM ONLINE")
        subtitle.setStyleSheet(f"color: {Theme.SUCCESS}; font-size: 14px; font-weight: bold; margin-top: 10px;")
        
        header.addWidget(title)
        header.addWidget(subtitle)
        header.addStretch()
        layout.addLayout(header)

        # Main Performance Graph Area
        graph_container = QFrame()
        graph_container.setStyleSheet(f"""
            background-color: {Theme.SURFACE};
            border: 1px solid #333;
            border-radius: 12px;
        """)
        shadow = QGraphicsDropShadowEffect(graph_container)
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 150))
        graph_container.setGraphicsEffect(shadow)
        
        graph_layout = QVBoxLayout(graph_container)
        graph_layout.setContentsMargins(20, 20, 20, 20)
        
        # Graph Header
        g_head = QHBoxLayout()
        self.cpu_label = QLabel("CPU LOAD: 0%")
        self.cpu_label.setStyleSheet(f"color: {Theme.PRIMARY}; font-weight: bold;")
        g_head.addWidget(self.cpu_label)
        g_head.addStretch()
        graph_layout.addLayout(g_head)
        
        # The Graph
        self.cpu_graph = GraphWidget(color=Theme.PRIMARY)
        graph_layout.addWidget(self.cpu_graph)
        
        layout.addWidget(graph_container)

        # Bottom Row: RAM + GPU + Scan
        bottom_row = QHBoxLayout()
        bottom_row.setSpacing(20)

        # RAM Card
        self.ram_card = self.create_mini_stat("RAM USAGE", "0%", Theme.SECONDARY)
        bottom_row.addWidget(self.ram_card)
        
        # GPU Card
        self.gpu_card = self.create_mini_stat("GPU MODEL", "Detecting...", Theme.ACCENT)
        bottom_row.addWidget(self.gpu_card)
        
        layout.addLayout(bottom_row)

        layout.addStretch()

        # Big Action Button
        action_container = QVBoxLayout()
        action_container.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.scan_btn = ModernButton("INITIATE DRIVER SCAN", filled=True)
        self.scan_btn.setFixedSize(300, 60)
        self.scan_btn.setStyleSheet(Theme.FILLED_BUTTON_STYLE + "font-size: 16px; border-radius: 30px;")
        self.scan_btn.clicked.connect(self.scan_requested.emit)
        
        action_container.addWidget(self.scan_btn)
        
        status_text = QLabel("Scan will analyze system drivers for critical updates.")
        status_text.setStyleSheet(f"color: {Theme.TEXT_SECONDARY}; margin-top: 15px; font-size: 12px;")
        status_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        action_container.addWidget(status_text)
        
        layout.addLayout(action_container)
        layout.addStretch()

    def create_mini_stat(self, title, value, color):
        frame = QFrame()
        frame.setStyleSheet(f"""
            background-color: {Theme.SURFACE};
            border-radius: 12px;
            border: 1px solid #333;
        """)
        l = QVBoxLayout(frame)
        t = QLabel(title)
        t.setStyleSheet(f"color: {Theme.TEXT_SECONDARY}; font-size: 12px; font-weight: bold;")
        
        v = QLabel(value)
        v.setStyleSheet(f"color: {color}; font-size: 24px; font-weight: bold;")
        v.setObjectName("val_lbl")
        
        l.addWidget(t)
        l.addWidget(v)
        return frame

    def update_mini_stat(self, frame, text):
        lbl = frame.findChild(QLabel, "val_lbl")
        lbl.setText(text)

    def start_monitoring(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000) # Faster updates for graph (1s)
        self.update_stats()

    def update_stats(self):
        # CPU
        cpu = self.system_info.get_cpu_info()
        usage = cpu['usage']
        self.cpu_label.setText(f"CPU LOAD: {usage}%")
        self.cpu_graph.add_point(usage)
        
        # RAM
        ram = self.system_info.get_ram_info()
        self.update_mini_stat(self.ram_card, f"{ram['percent']}%")
        
        # GPU
        if self.gpu_card.findChild(QLabel, "val_lbl").text() == "Detecting...":
             gpus = self.system_info.get_gpu_info()
             if gpus:
                 # Clean up gpu name
                 name = gpus[0]['name']
                 if len(name) > 20: name = name[:20] + "..."
                 self.update_mini_stat(self.gpu_card, name)
             else:
                 self.update_mini_stat(self.gpu_card, "Integrated")
