class Theme:
    # Palette: Neon Midnight
    BACKGROUND = "#09090b"      # Deepest Black
    SURFACE = "#18181b"         # Dark Grey (Cards)
    SURFACE_HOVER = "#27272a"   # Lighter Grey (Hover)
    SURFACE_LIGHT = SURFACE_HOVER # Alias for compatibility
    
    # Accents
    PRIMARY = "#00F0FF"         # FLuorescent Cyan (Tron style)
    PRIMARY_DIM = "#00a8b3"     # Dimmer Cyan
    SECONDARY = "#d946ef"       # Electric Purple/Magenta
    ACCENT = "#8b5cf6"          # Violet
    
    # Status
    SUCCESS = "#10b981"         # Emerald Green
    WARNING = "#f59e0b"         # Amber
    ERROR = "#ef4444"           # Red
    INFO = "#3b82f6"            # Blue
    
    # Text
    TEXT_PRIMARY = "#f4f4f5"    # Zinc 100
    TEXT_SECONDARY = "#a1a1aa"  # Zinc 400
    
    # Fonts
    FONT_FAMILY = "Segoe UI"
    FONT_MONO = "Consolas"

    # Global Styles
    MAIN_WINDOW_STYLE = f"""
        QMainWindow {{
            background-color: {BACKGROUND};
        }}
        QWidget {{
            font-family: 'Segoe UI', sans-serif;
            color: {TEXT_PRIMARY};
        }}
    """
    
    # Glassmorphism Card Style
    GLASS_CARD_STYLE = f"""
        QFrame {{
            background-color: {SURFACE};
            border: 1px solid #27272a;
            border-radius: 12px;
        }}
        QFrame:hover {{
            background-color: {SURFACE_HOVER};
            border: 1px solid {PRIMARY_DIM};
        }}
    """

    # Button Style (Cyberpunk)
    BUTTON_STYLE = f"""
        QPushButton {{
            background-color: transparent;
            color: {PRIMARY};
            border: 1px solid {PRIMARY};
            border-radius: 6px;
            padding: 10px 20px;
            font-weight: bold;
            font-size: 13px;
            letter-spacing: 1px;
        }}
        QPushButton:hover {{
            background-color: rgba(0, 240, 255, 0.1);
            border: 1px solid {PRIMARY};
            color: #fff;
        }}
        QPushButton:pressed {{
            background-color: rgba(0, 240, 255, 0.2);
        }}
    """
    
    FILLED_BUTTON_STYLE = f"""
         QPushButton {{
            background-color: {PRIMARY};
            color: #000;
            border: none;
            border-radius: 6px;
            padding: 10px 25px;
            font-weight: 900;
            font-size: 14px;
        }}
        QPushButton:hover {{
            background-color: #33f3ff;
        }}
    """

    PROGRESS_BAR_STYLE = f"""
        QProgressBar {{
            border: 1px solid #27272a;
            border-radius: 4px;
            background-color: #000;
            text-align: center;
            color: transparent;
        }}
        QProgressBar::chunk {{
            background-color: {SECONDARY};
            border-radius: 3px;
        }}
    """

    SCROLL_BAR_STYLE = f"""
        QScrollBar:vertical {{
            border: none;
            background: {BACKGROUND};
            width: 8px;
            margin: 0;
        }}
        QScrollBar::handle:vertical {{
            background: #3f3f46;
            min-height: 30px;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: #52525b;
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px; 
        }}
    """
