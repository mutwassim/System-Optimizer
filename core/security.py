import psutil
import wmi
import subprocess
import logging

class SecurityScanner:
    def __init__(self):
        self.wmi = wmi.WMI()
        try:
            self.wmi_sec = wmi.WMI(namespace="root/SecurityCenter2")
        except:
            self.wmi_sec = None

    def check_firewall(self):
        """
        Checks if Windows Firewall is enabled.
        Returns: bool
        """
        try:
            # Netsh is reliable for checking all profiles
            output = subprocess.check_output("netsh advfirewall show allprofiles state", shell=True).decode()
            if "ON" in output:
                return True
            return False
        except:
            return False

    def check_antivirus(self):
        """
        Checks for active Antivirus using SecurityCenter2.
        Returns: list of AV names or empty list
        """
        avs = []
        if not self.wmi_sec:
            return ["Unknown (WMI Error)"]
        
        try:
            for av in self.wmi_sec.AntivirusProduct():
                avs.append(av.displayName)
        except Exception as e:
            logging.error(f"AV Check failed: {e}")
        
        return avs

    def scan_network_processes(self):
        """
        Scans for processes with established network connections.
        Returns list of dicts: {pid, name, remote_ip, status}
        """
        suspicious = []
        try:
            for conn in psutil.net_connections(kind='inet'):
                if conn.status == 'ESTABLISHED' and conn.raddr:
                    try:
                        proc = psutil.Process(conn.pid)
                        name = proc.name()
                        
                        # Filter out common safe system processes to reduce noise if needed
                        # But user wants to see "spyware", so showing everything (browsers etc) is honest.
                        
                        suspicious.append({
                            "pid": conn.pid,
                            "name": name,
                            "remote_ip": f"{conn.raddr.ip}:{conn.raddr.port}",
                            "status": "Connected"
                        })
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
        except Exception as e:
            logging.error(f"Net Scan failed: {e}")
            
        # Deduplicate by PID
        unique_procs = {p['pid']: p for p in suspicious}.values()
        return list(unique_procs)

    def kill_process(self, pid):
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            return True, "Terminated"
        except Exception as e:
            return False, str(e)
