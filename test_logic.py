from core.scanner import DriverScanner
import json

def test():
    s = DriverScanner()
    drivers = s.scan_drivers()
    print(f"Total Drivers: {len(drivers)}")
    
    outdated = [d for d in drivers if d['status'] in ['Outdated', 'Critical']]
    print(f"Outdated/Critical Found: {len(outdated)}")
    
    for d in outdated[:5]:
        print(f"{d['status']} | {d['device_name']} | {d['date']}")

if __name__ == "__main__":
    test()
