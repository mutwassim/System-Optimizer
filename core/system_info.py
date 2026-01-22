import platform
import psutil
import wmi
import logging

class SystemInfo:
    def __init__(self):
        self.wmi_client = wmi.WMI()

    def get_os_info(self):
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "architecture": platform.machine()
        }

    def get_cpu_info(self):
        return {
            "name": platform.processor(),
            "cores": psutil.cpu_count(logical=False),
            "threads": psutil.cpu_count(logical=True),
            "usage": psutil.cpu_percent(interval=1)
        }

    def get_ram_info(self):
        mem = psutil.virtual_memory()
        return {
            "total": f"{mem.total / (1024**3):.2f} GB",
            "available": f"{mem.available / (1024**3):.2f} GB",
            "percent": mem.percent
        }

    def get_gpu_info(self):
        gpus = []
        try:
            for gpu in self.wmi_client.Win32_VideoController():
                gpus.append({
                    "name": gpu.Name,
                    "driver_version": gpu.DriverVersion
                })
        except Exception as e:
            logging.error(f"Failed to get GPU info: {e}")
        return gpus
