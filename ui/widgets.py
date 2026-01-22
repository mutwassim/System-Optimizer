from PyQt6.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout, QPushButton, QFrame, QGraphicsDropShadowEffect, QCheckBox
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor
from .theme import Theme

class ModernButton(QPushButton):
    def __init__(self, text, parent=None, filled=False):
        super().__init__(text, parent)
        style = Theme.FILLED_BUTTON_STYLE if filled else Theme.BUTTON_STYLE
        self.setStyleSheet(style)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Add glow effect
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        color = QColor(Theme.PRIMARY) if filled else QColor(Theme.PRIMARY_DIM)
        shadow.setColor(color)
        shadow.setOffset(0, 0)
        self.setGraphicsEffect(shadow)

class DriverCard(QFrame):
    update_clicked = pyqtSignal(str) # Emits device name/id

    def __init__(self, device_name, manufacturer, version, date, status="Outdated", parent=None):
        super().__init__(parent)
        self.setStyleSheet(Theme.GLASS_CARD_STYLE)
        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(20)

        # Checkbox (Leftmost)
        self.checkbox = QCheckBox()
        self.checkbox.setStyleSheet(f"""
            QCheckBox::indicator {{
                width: 20px;
                height: 20px;
                border: 2px solid #52525b;
                border-radius: 4px;
                background: {Theme.SURFACE};
            }}
            QCheckBox::indicator:checked {{
                background: {Theme.PRIMARY};
                border: 2px solid {Theme.PRIMARY};
            }}
            QCheckBox::indicator:hover {{
                border: 2px solid {Theme.PRIMARY};
            }}
        """)
        # Only show checkbox if update is recommended/available (not for System/UpToDate)
        if status in ["Outdated", "Critical"]:
            self.checkbox.setVisible(True)
            self.checkbox.setChecked(True) # Verified: Auto-select outdated
        else:
             self.checkbox.setVisible(False)
             self.checkbox.setChecked(False)

        self.layout.addWidget(self.checkbox)

        # Icon/Status Indicator (Left)
        self.status_indicator = QLabel()
        self.status_indicator.setFixedSize(10, 50)
        
        status_color = Theme.WARNING # Default fallback
        if status == "Up to date":
            status_color = Theme.SUCCESS
        elif status == "Critical":
            status_color = Theme.ERROR
        elif status == "System Default":
            status_color = Theme.INFO
        elif status == "Restart Required":
            status_color = Theme.SUCCESS
            
        self.status_indicator.setStyleSheet(f"background-color: {status_color}; border-radius: 5px;")
        self.layout.addWidget(self.status_indicator)

        # Text Info (Middle)
        text_layout = QVBoxLayout()
        text_layout.setSpacing(5)
        
        self.name_label = QLabel(device_name)
        self.name_label.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {Theme.TEXT_PRIMARY};")
        
        self.details_label = QLabel(f"{manufacturer} | v{version} | {date}")
        self.details_label.setStyleSheet(f"font-size: 12px; color: {Theme.TEXT_SECONDARY};")
        
        text_layout.addWidget(self.name_label)
        text_layout.addWidget(self.details_label)
        self.layout.addLayout(text_layout)
        
        self.layout.addStretch()

        # Action Button (Right)
        self.action_layout = QHBoxLayout() # Container for dynamic replacement
        if status not in ["Up to date", "Restart Required"]:
             self.create_update_btn()
        else:
             self.create_ok_label()
        
        self.layout.addLayout(self.action_layout)

    def create_update_btn(self):
        self.update_btn = ModernButton("UPDATE", filled=True)
        self.update_btn.setFixedSize(100, 35)
        self.update_btn.clicked.connect(lambda: self.update_clicked.emit(self.name_label.text()))
        self.action_layout.addWidget(self.update_btn)

    def create_ok_label(self, text="✔ OK"):
        self.ok_label = QLabel(text)
        self.ok_label.setStyleSheet(f"color: {Theme.SUCCESS}; font-weight: bold; font-size: 14px;")
        self.action_layout.addWidget(self.ok_label)

    def mark_updated(self):
        # Change status strip
        self.status_indicator.setStyleSheet(f"background-color: {Theme.SUCCESS}; border-radius: 5px;")
        # Remove button, add label
        if hasattr(self, 'update_btn'):
            self.update_btn.setParent(None)
        if hasattr(self, 'ok_label'):
             self.ok_label.setParent(None)
             
        self.create_ok_label("Pending Restart")
        
        # Hide checkbox
        if self.checkbox.isVisible():
            self.checkbox.setChecked(False)
            self.checkbox.setVisible(False)

    def is_checked(self):
        return self.checkbox.isChecked()

    def set_checked(self, checked):
        if self.checkbox.isVisible():
            self.checkbox.setChecked(checked)
