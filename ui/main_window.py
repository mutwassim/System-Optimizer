from PyQt6.QtWidgets import QMainWindow, QStackedWidget, QWidget, QVBoxLayout, QLabel, QHBoxLayout, QPushButton, QFrame
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from .theme import Theme
from .dashboard import Dashboard
from .scan_results import ScanResults
from .optimize_page import OptimizePage
from .security_page import SecurityPage
from core.scanner import DriverScanner

class ScanThread(QThread):
    scan_finished = pyqtSignal(list)
    
    def run(self):
        scanner = DriverScanner()
        drivers = scanner.scan_drivers()
        self.scan_finished.emit(drivers)

class SidebarButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCheckable(True)
        self.setAutoExclusive(True)
        self.setFixedSize(200, 50)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {Theme.TEXT_SECONDARY};
                font-size: 14px;
                text-align: left;
                padding-left: 30px;
                border: none;
                border-left: 3px solid transparent;
                font-weight: 500;
            }}
            QPushButton:checked {{
                background-color: rgba(0, 240, 255, 0.05);
                color: {Theme.PRIMARY};
                border-left: 3px solid {Theme.PRIMARY};
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: rgba(255, 255, 255, 0.03);
            }}
        """)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Driver Updater Pro")
        self.resize(1100, 750)
        self.setStyleSheet(Theme.MAIN_WINDOW_STYLE)
        
        # Main Layout (Horizontal: Sidebar | Content)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(220)
        self.sidebar.setStyleSheet(f"background-color: {Theme.SURFACE}; border-right: 1px solid {Theme.SURFACE_LIGHT};")
        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setContentsMargins(0, 0, 0, 0)
        self.sidebar_layout.setSpacing(10)
        
        # App Logo/Title in Sidebar
        title_lbl = QLabel("GAMER\nUPDATER")
        title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_lbl.setStyleSheet(f"color: {Theme.PRIMARY}; font-size: 20px; font-weight: bold; padding: 30px 0;")
        self.sidebar_layout.addWidget(title_lbl)
        
        # Nav Buttons
        self.btn_dashboard = SidebarButton("DRIVERS")
        self.btn_boost = SidebarButton("BOOST")
        self.btn_security = SidebarButton("SECURITY")
        
        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0))
        self.btn_boost.clicked.connect(lambda: self.switch_page(2))
        self.btn_security.clicked.connect(lambda: self.switch_page(3))
        
        self.sidebar_layout.addWidget(self.btn_dashboard)
        self.sidebar_layout.addWidget(self.btn_boost)
        self.sidebar_layout.addWidget(self.btn_security)
        self.sidebar_layout.addStretch()
        
        self.main_layout.addWidget(self.sidebar)
        
        # Content Stack
        self.stack = QStackedWidget()
        self.main_layout.addWidget(self.stack)
        
        # Pages
        self.dashboard = Dashboard()
        self.results_page = ScanResults()
        self.optimize_page = OptimizePage()
        self.security_page = SecurityPage()
        
        self.stack.addWidget(self.dashboard)      # Index 0
        self.stack.addWidget(self.results_page)   # Index 1
        self.stack.addWidget(self.optimize_page)  # Index 2
        self.stack.addWidget(self.security_page)  # Index 3
        
        # Initial State
        self.btn_dashboard.setChecked(True)
        
        # Connections
        self.dashboard.scan_requested.connect(self.start_scan)
        self.results_page.back_requested.connect(self.go_home)

    def switch_page(self, index):
        self.stack.setCurrentIndex(index)

    def start_scan(self):
        # Disable button
        self.dashboard.scan_btn.setEnabled(False)
        self.dashboard.scan_btn.setText("SCANNING...")
        
        self.scan_thread = ScanThread()
        self.scan_thread.scan_finished.connect(self.on_scan_finished)
        self.scan_thread.start()

    def on_scan_finished(self, drivers):
        self.dashboard.scan_btn.setEnabled(True)
        self.dashboard.scan_btn.setText("START SCAN")
        
        self.results_page.populate_results(drivers)
        self.stack.setCurrentIndex(1) # Go to results

    def go_home(self):
        self.stack.setCurrentIndex(0)
        self.btn_dashboard.setChecked(True)
