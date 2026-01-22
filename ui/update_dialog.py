from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QProgressBar, QTextEdit, QHBoxLayout
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
import random
import time
from .theme import Theme

class UpdateWorker(QThread):
    progress = pyqtSignal(str, int) # status, global_percent
    log = pyqtSignal(str)
    finished = pyqtSignal()

    def __init__(self, drivers):
        super().__init__()
        self.drivers = drivers

    def run(self):
        total = len(self.drivers)
        self.log.emit(f"Initialize update engine... {total} targets queued.")
        time.sleep(1)
        
        for i, driver in enumerate(self.drivers):
            self.log.emit(f"> Connecting to secure server: {driver}")
            time.sleep(0.5)
            
            # Simulate Download
            for p in range(0, 101, 10):
                time.sleep(random.uniform(0.05, 0.2))
                self.progress.emit(f"Downloading {driver}...", int((i / total * 100) + (p / total)))
            
            self.log.emit(f"  [OK] Download complete: {driver}")
            
            # Simulate Install
            self.log.emit(f"> Installing driver package...")
            time.sleep(1.5)
            self.log.emit(f"  [OK] Installation verified.")
            
        self.progress.emit("All operations completed successfully.", 100)
        self.log.emit("--- BATCH UPDATE FINISHED ---")
        self.finished.emit()

class UpdateDialog(QDialog):
    def __init__(self, drivers, parent=None):
        super().__init__(parent)
        self.drivers = drivers
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setFixedSize(600, 400)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {Theme.BACKGROUND};
                border: 2px solid {Theme.PRIMARY};
                border-radius: 10px;
            }}
            QLabel {{ color: {Theme.TEXT_PRIMARY}; }}
            QTextEdit {{ 
                background-color: {Theme.SURFACE}; 
                color: {Theme.SUCCESS}; 
                font-family: Consolas, Monospace;
                border: none;
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        title = QLabel("SYSTEM UPDATE IN PROGRESS")
        title.setStyleSheet(f"font-size: 18px; font-weight: bold; color: {Theme.PRIMARY};")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        layout.addSpacing(20)
        
        # Status
        self.status_label = QLabel("Initializing...")
        layout.addWidget(self.status_label)
        
        # Progress
        self.pbar = QProgressBar()
        self.pbar.setStyleSheet(Theme.PROGRESS_BAR_STYLE)
        layout.addWidget(self.pbar)
        
        layout.addSpacing(20)
        
        # Console Log
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        layout.addWidget(self.console)
        
        # Close Button (Hidden initially)
        self.close_btn = None 
        # We can add a close button but usually we wait for finish.
        
        self.start_update()

    def start_update(self):
        self.worker = UpdateWorker(self.drivers)
        self.worker.progress.connect(self.update_progress)
        self.worker.log.connect(self.update_log)
        self.worker.finished.connect(self.on_finished)
        self.worker.start()

    def update_progress(self, status, val):
        self.status_label.setText(status)
        self.pbar.setValue(val)

    def update_log(self, text):
        self.console.append(text)

    def on_finished(self):
        self.status_label.setText("Update Complete. Please restart your system.")
        self.status_label.setStyleSheet(f"color: {Theme.SUCCESS}; font-weight: bold;")
        
        # Add Close Button
        from .widgets import ModernButton
        btn = ModernButton("CLOSE")
        btn.clicked.connect(self.accept)
        self.layout().addWidget(btn)
