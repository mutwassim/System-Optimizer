from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt, QTimer, QPointF
from PyQt6.QtGui import QPainter, QPainterPath, QPen, QColor, QGradient, QLinearGradient
from .theme import Theme

class GraphWidget(QWidget):
    def __init__(self, color=Theme.PRIMARY, parent=None):
        super().__init__(parent)
        self.data_points = [0.0] * 60 # Store last 60 points
        self.line_color = QColor(color)
        self.fill_color = QColor(color)
        self.fill_color.setAlpha(30) # Transparent fill
        
        self.setFixedHeight(150)
        self.setStyleSheet("background-color: transparent;")

    def add_point(self, value):
        self.data_points.pop(0)
        self.data_points.append(value)
        self.update() # Trigger repaint

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height()
        
        # Scaling
        x_step = width / (len(self.data_points) - 1)
        
        path = QPainterPath()
        path.moveTo(0, height) # Start bottom-left
        
        # Determine path
        first_point = True
        
        for i, val in enumerate(self.data_points):
            x = i * x_step
            # Invert Y because 0 is top
            # map value 0..100 to height..0
            y = height - (val / 100.0 * height)
            
            if first_point:
                path.lineTo(x, y) # Move to first data point start (visually)
                first_point = False
            else:
                path.lineTo(x, y)
        
        path.lineTo(width, height) # Close shape to bottom-right
        path.closeSubpath()

        # Draw Fill
        gradient = QLinearGradient(0, 0, 0, height)
        gradient.setColorAt(0, self.fill_color)
        gradient.setColorAt(1, QColor(0, 0, 0, 0)) # Fade to transparent
        
        painter.fillPath(path, gradient)
        
        # Draw Line (Redo path just for line to avoid closing loop at bottom)
        line_path = QPainterPath()
        for i, val in enumerate(self.data_points):
            x = i * x_step
            y = height - (val / 100.0 * height)
            if i == 0:
                line_path.moveTo(x, y)
            else:
                line_path.lineTo(x, y)

        pen = QPen(self.line_color)
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawPath(line_path)
