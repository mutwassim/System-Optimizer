from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QFrame, QHBoxLayout, QCheckBox, QMessageBox
from PyQt6.QtCore import Qt, pyqtSignal, QUrl
from PyQt6.QtGui import QDesktopServices
from .theme import Theme
from .widgets import DriverCard, ModernButton
from .update_dialog import UpdateDialog

class ScanResults(QWidget):
    back_requested = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.driver_cards = []
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header Area
        header = QHBoxLayout()
        
        # Select All Checkbox
        self.select_all_cb = QCheckBox("Select All")
        self.select_all_cb.setStyleSheet(f"""
            QCheckBox {{ color: {Theme.TEXT_SECONDARY}; font-size: 14px; spacing: 10px; }}
            QCheckBox::indicator {{ width: 18px; height: 18px; border: 1px solid {Theme.SURFACE_LIGHT}; border-radius: 4px; background: {Theme.SURFACE}; }}
            QCheckBox::indicator:checked {{ background: {Theme.PRIMARY}; border: 1px solid {Theme.PRIMARY}; }}
        """)
        self.select_all_cb.stateChanged.connect(self.toggle_all)
        header.addWidget(self.select_all_cb)

        header.addSpacing(20)

        self.title = QLabel("SCAN RESULTS")
        self.title.setStyleSheet(f"color: {Theme.TEXT_PRIMARY}; font-size: 24px; font-weight: bold;")
        header.addWidget(self.title)
        
        header.addStretch()
        
        self.update_all_btn = ModernButton("UPDATE SELECTED")
        self.update_all_btn.setFixedSize(160, 35)
        self.update_all_btn.setStyleSheet(Theme.BUTTON_STYLE + f"background-color: {Theme.PRIMARY}; color: {Theme.BACKGROUND}; border: none;") # Primary accent
        self.update_all_btn.clicked.connect(self.start_batch_update)
        header.addWidget(self.update_all_btn)

        header.addSpacing(10)

        back_btn = ModernButton("BACK")
        back_btn.setFixedSize(80, 30)
        back_btn.clicked.connect(self.back_requested.emit)
        header.addWidget(back_btn)
        
        layout.addLayout(header)

        # Scroll Area for drivers
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet(Theme.SCROLL_BAR_STYLE)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet(f"background-color: {Theme.BACKGROUND};")
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setSpacing(10)
        self.scroll_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        self.scroll.setWidget(self.scroll_content)
        layout.addWidget(self.scroll)

    def populate_results(self, drivers):
        # Clear existing
        for i in reversed(range(self.scroll_layout.count())): 
            self.scroll_layout.itemAt(i).widget().setParent(None)
        
        self.driver_cards = []
        outdated_count = 0
        
        for driver in drivers:
            # Use status from scanner
            status = driver['status']
            
            if status in ["Outdated", "Critical"]:
                 outdated_count += 1
            
            card = DriverCard(
                driver['device_name'], 
                driver['manufacturer'],
                driver['version'],
                driver['date'],
                status=status
            )
            card.update_clicked.connect(self.handle_update)
            self.scroll_layout.addWidget(card)
            self.driver_cards.append(card)
            
        self.title.setText(f"RESULTS ({outdated_count} Outdated)")
        self.select_all_cb.setChecked(True) # Default Select All

    def toggle_all(self, state):
        checked = state == Qt.CheckState.Checked.value
        for card in self.driver_cards:
            card.set_checked(checked)

    def start_batch_update(self):
        selected_drivers = []
        # Store mapping of name -> card to easily update them later
        selected_cards = []
        
        for card in self.driver_cards:
            if card.is_checked():
                selected_drivers.append(card.name_label.text())
                selected_cards.append(card)
        
        if not selected_drivers:
            return

        dialog = UpdateDialog(selected_drivers, self)
        if dialog.exec(): # If accepted (Close button clicked after finish)
            for card in selected_cards:
                card.mark_updated()
            
            # Recalculate count (visual only)
            current_text = self.title.text()
            if "(" in current_text:
                prefix = current_text.split('(')[0]
                self.title.setText(f"{prefix}(Re-scan required)")

    def handle_update(self, device_name):
        # Fallback to single update if needed
        # Smart Assist: Open Google Search for the driver
        query = f"{device_name} driver download"
        url = QUrl(f"https://www.google.com/search?q={query}")
        QDesktopServices.openUrl(url)
