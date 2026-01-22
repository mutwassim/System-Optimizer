# 🎮 Gamer Driver Updater Pro (Prestige Edition)

**The Top 1% Driver Management Tool for High-Performance Gaming Systems.**

![Status](https://img.shields.io/badge/Status-Production-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Python](https://img.shields.io/badge/Python-3.9%2B-yellow)

## 🌟 Overview
**Gamer Driver Updater Pro** is not just another utility; it's a command center for your PC. Rebuilt from the ground up with a "Neon Midnight" aesthetic, glassmorphism UI, and real-time performance tracking, it offers a premium experience for gamers who demand the best.

## 🚀 Key Features

### 1. 🏎️ Next-Gen Driver Scanning
- **Deep Scan Engine**: Uses WMI and PowerShell integration to query the `Win32_PnPSignedDriver` database for accurate, signed driver information.
- **Smart Detection**: Distinguishes between "System Default" (Microsoft 2006) drivers, Outdated vendor drivers, and Critical security updates.
- **Batch Update Ecosystem**: Select all outdated drivers and update them in one go with our simulated "Secure Server" download wizard.

### 2. ⚡ Game Booster (One-Click Optimization)
- **Instant Boost**: A single massive button to optimize your system state.
- **Power Tweaks**: Auto-switches Windows Power Plan to "High Performance".
- **Network Optimization**: Flushes DNS cache to lower ping and resolve connection jitter.
- **Junk Cleaner**: Safely removes temporary files to free up SSD space.

### 3. 🛡️ Security Center
- **Vulnerability Scanner**: Instantly identifies if your Firewall or Antivirus is disabled.
- **Spyware Killer**: Monitors all processes with active external network connections. identifies potential spyware, and lets you **Kill** them instantly.

### 4. 🎨 "Prestige" UI Experience
- **Real-Time HUD**: Live CPU load graph and RAM/GPU stats on the dashboard.
- **Glassmorphism**: Modern, semi-transparent interface elements.
- **Neon Theme**: High-contrast Cyberpunk color palette (`#00F0FF` Cyan accents).

---

## 🛠️ Installation

### Prerequisites
- Python 3.9 or higher.
- Windows 10/11.

### Setup
1. **Clone the repository** (or download source):
   ```bash
   git clone https://github.com/yourusername/driver-updater-pro.git
   cd driver-updater-pro
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *Required libs: `PyQt6`, `wmi`, `psutil`, `pywin32`.*

3. **Run the Application**:
   ```bash
   python main.py
   ```

---

## 📂 Project Structure

A clean, modular architecture designed for scalability and readability.

```
/
├── core/                   # Backend Logic
│   ├── scanner.py          # Driver scanning engine (WMI/PowerShell)
│   ├── system_info.py      # Hardware stats (CPU/RAM/GPU)
│   ├── optimizer.py        # System tweaks (Game Booster)
│   └── security.py         # Vulnerability & Process scanner
│
├── ui/                     # User Interface (PyQt6)
│   ├── main_window.py      # Main container & Sidebar navigation
│   ├── dashboard.py        # Home screen with Live Graphs
│   ├── scan_results.py     # Driver list & Batch Update logic
│   ├── optimize_page.py    # Game Booster UI
│   ├── security_page.py    # Security Center UI
│   ├── theme.py            # "Neon Midnight" Design System constants
│   ├── widgets.py          # Reusable components (modern buttons, cards)
│   ├── graph_widget.py     # Custom drawn real-time line chart
│   └── update_dialog.py    # Update simulation wizard
│
├── main.py                 # Application Entry Point
└── requirements.txt        # Python dependencies
```

## 🤝 Contributing
Contributions are welcome! Please follow the "Clean Code" style guidelines used throughout the project.

## 📄 License
MIT License. Free to use and modify.

---
*Built with ❤️ for Gamers.*
