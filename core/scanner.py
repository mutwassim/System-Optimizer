import subprocess
import json
import logging
from datetime import datetime

class DriverScanner:
    def __init__(self):
        pass

    def scan_drivers(self):
        """
        Scans for drivers using PowerShell for detailed info including dates.
        Returns a list of dictionaries sorted with customized priorities.
        """
        drivers = []
        # PowerShell command to get driver details
        # using Win32_PnPSignedDriver is standard for signed drivers.
        ps_command = "Get-WmiObject Win32_PnPSignedDriver | Select-Object DeviceName, Manufacturer, DriverVersion, DriverDate, HardWareID | ConvertTo-Json -Depth 1"
        
        try:
            # Run PowerShell command
            # Creation flags to hide the console window completely if needed, though Popen usually handles it.
            process = subprocess.Popen(["powershell", "-Command", ps_command], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            stdout, stderr = process.communicate()
            
            if process.returncode != 0:
                logging.error(f"PowerShell Error: {stderr}")
                return []

            if not stdout.strip():
                return []

            try:
                data = json.loads(stdout)
            except json.JSONDecodeError:
                # Sometimes PS returns incomplete JSON if buffer is limited, or empty list
                return []
            
            # If only one result, json might return a dict instead of list
            if isinstance(data, dict):
                data = [data]

            current_date = datetime.now()

            for item in data:
                # Filter out valid drivers
                if item.get("DeviceName") and item.get("DriverVersion"):
                    device_name = item.get("DeviceName")
                    manufacturer = item.get("Manufacturer")
                    version = item.get("DriverVersion")
                    raw_date = item.get("DriverDate", "")
                    
                    # Microsoft drivers are often "2006" or system generic, usually we can ignore them or flag them differently.
                    # For now, let's treat everything equally but maybe skip "Microsoft" if we want to reduce noise.
                    # But the user wants "complete", so we include them.

                    fmt_date_str = self._parse_wmi_date(raw_date)
                    status = "Up to date"
                    
                    is_system_driver = False
                    if "Microsoft" in manufacturer and "2006" in fmt_date_str:
                        is_system_driver = True
                        status = "System Default"

                    # Logic: If date is older than 365 days -> Outdated
                    # Note: "Unknown" dates are skipped for status checks
                    if fmt_date_str != "Unknown" and not is_system_driver:
                        try:
                            # fmt_date_str is YYYY-MM-DD
                            d_obj = datetime.strptime(fmt_date_str, "%Y-%m-%d")
                            delta = current_date - d_obj
                            
                            # Heuristic: 
                            # > 1 year (365 days) = Outdated
                            # > 3 years = Critical
                            if delta.days > 365:
                                status = "Outdated"
                            if delta.days > 1095: # 3 years
                                status = "Critical"
                                
                        except ValueError:
                            pass

                    drivers.append({
                        "device_name": device_name,
                        "manufacturer": manufacturer,
                        "version": version,
                        "date": fmt_date_str,
                        "status": status,
                        "hardware_id": item.get("HardWareID", "")
                    })
            
            # Sort: Critical -> Outdated -> System Default -> Up to date
            def status_priority(d):
                s = d["status"]
                if s == "Critical": return 0
                if s == "Outdated": return 1
                if s == "System Default": return 2
                return 3
            
            drivers.sort(key=status_priority)
                    
        except Exception as e:
            logging.error(f"Scan failed: {e}")
            
        return drivers

    def _parse_wmi_date(self, wmi_date):
        if not wmi_date:
            return "Unknown"
        try:
            # WMI date format: YYYYMMDDHHMMSS.mmmmm+sso
            # e.g. 20180911000000.000000+000
            if "." in wmi_date:
                part = wmi_date.split('.')[0]
                if len(part) == 14:
                    dt = datetime.strptime(part, "%Y%m%d%H%M%S")
                    return dt.strftime("%Y-%m-%d")
            return wmi_date
        except ValueError:
            return wmi_date
