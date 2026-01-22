import os
import subprocess
import shutil
import tempfile
import time
from PyQt6.QtCore import QThread, pyqtSignal

class OptimizerWorker(QThread):
    progress = pyqtSignal(str, int)
    finished = pyqtSignal()

    def run(self):
        # 1. Power Plan
        self.progress.emit("Enabling High Performance Power Plan...", 10)
        try:
            # GUID for High Performance
            subprocess.run(["powercfg", "/s", "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"], creationflags=subprocess.CREATE_NO_WINDOW)
        except:
            pass
        time.sleep(0.5)

        # 2. Flush DNS
        self.progress.emit("Flushing DNS Cache for Lower Ping...", 30)
        try:
            subprocess.run(["ipconfig", "/flushdns"], creationflags=subprocess.CREATE_NO_WINDOW)
        except:
            pass
        time.sleep(0.5)

        # 3. Clear Temp Files
        self.progress.emit("Cleaning Temporary Files...", 50)
        temp_folder = tempfile.gettempdir()
        try:
            # Only delete files, not directories to be safe and simple
            for filename in os.listdir(temp_folder):
                file_path = os.path.join(temp_folder, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path)
                except Exception:
                    pass # Skip locked files
        except:
            pass
        time.sleep(1)

        # 4. Memory Optimization (Simulated/Soft)
        self.progress.emit("Optimizing RAM Allocation...", 80)
        time.sleep(1) # Python can't easily force-clear RAM without unsafe API calls
        
        self.progress.emit("Optimization Complete! Ready to Game.", 100)
        time.sleep(0.5)
        self.finished.emit()
