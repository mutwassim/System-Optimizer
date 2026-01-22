from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QScrollArea, QFrame
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from .theme import Theme
from .widgets import ModernButton
from core.security import SecurityScanner

class ThreatCard(QFrame):
    kill_requested = pyqtSignal(int) # pid

    def __init__(self, pid, name, ip, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Theme.SURFACE};
                border: 1px solid {Theme.ERROR};
                border-radius: 8px;
            }}
            QLabel {{ border: none; }}
        """)
        self.pid = pid
        layout = QHBoxLayout(self)
        
        # Info
        info_layout = QVBoxLayout()
        name_lbl = QLabel(f"{name}")
        name_lbl.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-weight: bold; font-size: 14px;")
        
        detail_lbl = QLabel(f"PID: {pid} | Connection: {ip}")
        detail_lbl.setStyleSheet(f"color: {Theme.TEXT_SECONDARY}; font-size: 12px;")
        
        info_layout.addWidget(name_lbl)
        info_layout.addWidget(detail_lbl)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # Kill Button
        kill_btn = ModernButton("KILL TASK")
        kill_btn.setFixedSize(100, 30)
        kill_btn.setStyleSheet(Theme.BUTTON_STYLE + f"background-color: {Theme.ERROR}; border: none;")
        kill_btn.clicked.connect(lambda: self.kill_requested.emit(pid))
        layout.addWidget(kill_btn)

class SecurityPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.scanner = SecurityScanner()
        self.setup_ui()
        # Auto-scan on load? Or manual? Let's do auto for dashboard feel.
        QTimer.singleShot(500, self.run_scan)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header
        title = QLabel("SECURITY CENTER")
        title.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-size: 28px; font-weight: bold;")
        layout.addWidget(title)

        # Vulnerability Section
        vuln_layout = QHBoxLayout()
        
        self.fw_card = self.create_status_card("Firewall", "Checking...", Theme.WARNING)
        self.av_card = self.create_status_card("Antivirus", "Checking...", Theme.WARNING)
        
        vuln_layout.addWidget(self.fw_card)
        vuln_layout.addWidget(self.av_card)
        
        layout.addLayout(vuln_layout)

        # Network Monitor Section
        layout.addSpacing(20)
        mon_title = QLabel("SUSPICIOUS NETWORK ACTIVITY (Potential Spyware)")
        mon_title.setStyleSheet(f"color: {Theme.ERROR}; font-size: 18px; font-weight: bold;")
        layout.addWidget(mon_title)

        # Scroll Area for Threats
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet(Theme.SCROLL_BAR_STYLE)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet(f"background-color: {Theme.BACKGROUND};")
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll)
        
        # Refresh Button
        refresh_btn = ModernButton("RESCAN SYSTEM")
        refresh_btn.clicked.connect(self.run_scan)
        layout.addWidget(refresh_btn, alignment=Qt.AlignmentFlag.AlignRight)

    def create_status_card(self, title, status, color):
        frame = QFrame()
        frame.setFixedHeight(100)
        frame.setStyleSheet(f"background-color: {Theme.SURFACE}; border-radius: 10px; border-left: 5px solid {color};")
        
        l = QVBoxLayout(frame)
        t = QLabel(title)
        t.setStyleSheet(f"color: {Theme.TEXT_SECONDARY}; font-size: 14px; border: none;")
        s = QLabel(status)
        s.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-weight: bold; font-size: 20px; border: none;")
        s.setObjectName("status_lbl") # Tag for update
        
        l.addWidget(t)
        l.addWidget(s)
        return frame

    def update_card(self, frame, status, is_safe):
        lbl = frame.findChild(QLabel, "status_lbl")
        lbl.setText(status)
        color = Theme.SUCCESS if is_safe else Theme.ERROR
        frame.setStyleSheet(f"background-color: {Theme.SURFACE}; border-radius: 10px; border-left: 5px solid {color};")

    def run_scan(self):
        # 1. Firewall
        fw_on = self.scanner.check_firewall()
        self.update_card(self.fw_card, "Active" if fw_on else "Disabled", fw_on)
        
        # 2. AV
        avs = self.scanner.check_antivirus()
        av_text = ", ".join(avs) if avs else "None Detected"
        self.update_card(self.av_card, av_text, bool(avs))
        
        # 3. Network Processes
        procs = self.scanner.scan_network_processes()
        self.populate_threats(procs)

    def populate_threats(self, procs):
        # Clear
        for i in reversed(range(self.scroll_layout.count())): 
            self.scroll_layout.itemAt(i).widget().setParent(None)
            
        if not procs:
            safe_lbl = QLabel("No active network threats detected.")
            safe_lbl.setStyleSheet(f"color: {Theme.SUCCESS}; font-size: 16px; margin-top: 20px;")
            safe_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.scroll_layout.addWidget(safe_lbl)
            return

        for p in procs:
            card = ThreatCard(p['pid'], p['name'], p['remote_ip'])
            card.kill_requested.connect(self.handle_kill)
            self.scroll_layout.addWidget(card)

    def handle_kill(self, pid):
        success, msg = self.scanner.kill_process(pid)
        if success:
            self.run_scan() # Refresh list
