#!/usr/bin/env python3
"""
Sentinel - Raspberry Pi System Monitor
Monitors CPU temperature and RAM usage, logging alerts when thresholds are exceeded.
"""

import time
import csv
import os
from datetime import datetime
from pathlib import Path

# Configuration
CHECK_INTERVAL = 60  # seconds
TEMP_THRESHOLD = 60  # °C
RAM_THRESHOLD = 80   # percentage
LOG_FILE = "sentinel_log.csv"

# Get the directory where the script is located
SCRIPT_DIR = Path(__file__).parent.resolve()
LOG_PATH = SCRIPT_DIR / LOG_FILE


def get_cpu_temperature():
    """
    Read CPU temperature from /sys/class/thermal/
    Falls back to psutil if available.
    """
    try:
        # Try reading from thermal zone (Raspberry Pi standard location)
        temp_file = "/sys/class/thermal/thermal_zone0/temp"
        if os.path.exists(temp_file):
            with open(temp_file, 'r') as f:
                temp = float(f.read().strip()) / 1000.0
                return temp
    except Exception as e:
        print(f"Error reading temperature from thermal zone: {e}")
    
    # Fallback to psutil if installed
    try:
        import psutil
        temps = psutil.sensors_temperatures()
        if 'cpu_thermal' in temps:
            return temps['cpu_thermal'][0].current
        elif 'coretemp' in temps:
            return temps['coretemp'][0].current
    except ImportError:
        print("psutil not installed. Install with: pip3 install psutil")
    except Exception as e:
        print(f"Error reading temperature with psutil: {e}")
    
    return None


def get_ram_usage():
    """
    Read RAM usage from /proc/meminfo
    Falls back to psutil if available.
    """
    try:
        # Read from /proc/meminfo
        with open('/proc/meminfo', 'r') as f:
            lines = f.readlines()
        
        mem_info = {}
        for line in lines:
            parts = line.split(':')
            if len(parts) == 2:
                key = parts[0].strip()
                value = int(parts[1].strip().split()[0])  # Remove 'kB' unit
                mem_info[key] = value
        
        mem_total = mem_info.get('MemTotal', 0)
        mem_available = mem_info.get('MemAvailable', 0)
        mem_used = mem_total - mem_available
        
        if mem_total > 0:
            ram_percent = (mem_used / mem_total) * 100
            return ram_percent
    except Exception as e:
        print(f"Error reading RAM from /proc/meminfo: {e}")
    
    # Fallback to psutil if installed
    try:
        import psutil
        return psutil.virtual_memory().percent
    except ImportError:
        print("psutil not installed. Install with: pip3 install psutil")
    except Exception as e:
        print(f"Error reading RAM with psutil: {e}")
    
    return None


def initialize_log():
    """Initialize the CSV log file with headers if it doesn't exist."""
    if not LOG_PATH.exists():
        with open(LOG_PATH, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'CPU_Temp_C', 'RAM_Usage_Percent', 'Alert_Reason'])
        print(f"Log file created: {LOG_PATH}")


def log_alert(cpu_temp, ram_usage, reason):
    """Append an alert entry to the CSV log."""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    with open(LOG_PATH, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, f"{cpu_temp:.2f}" if cpu_temp else "N/A", 
                        f"{ram_usage:.2f}" if ram_usage else "N/A", reason])
    
    print(f"[{timestamp}] ALERT: {reason} (Temp: {cpu_temp}°C, RAM: {ram_usage}%)")


def monitor():
    """Main monitoring loop."""
    print("=" * 60)
    print("Sentinel System Monitor Started")
    print("=" * 60)
    print(f"Temperature Threshold: {TEMP_THRESHOLD}°C")
    print(f"RAM Threshold: {RAM_THRESHOLD}%")
    print(f"Check Interval: {CHECK_INTERVAL} seconds")
    print(f"Log File: {LOG_PATH}")
    print("=" * 60)
    
    initialize_log()
    
    while True:
        try:
            cpu_temp = get_cpu_temperature()
            ram_usage = get_ram_usage()
            
            # Check thresholds
            alerts = []
            if cpu_temp is not None and cpu_temp > TEMP_THRESHOLD:
                alerts.append(f"CPU temperature exceeded ({cpu_temp:.2f}°C > {TEMP_THRESHOLD}°C)")
            
            if ram_usage is not None and ram_usage > RAM_THRESHOLD:
                alerts.append(f"RAM usage exceeded ({ram_usage:.2f}% > {RAM_THRESHOLD}%)")
            
            # Log if any alerts triggered
            if alerts:
                reason = "; ".join(alerts)
                log_alert(cpu_temp, ram_usage, reason)
            else:
                # Print status even when no alert
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                temp_str = f"{cpu_temp:.2f}°C" if cpu_temp is not None else "N/A"
                ram_str = f"{ram_usage:.2f}%" if ram_usage is not None else "N/A"
                print(f"[{timestamp}] OK - Temp: {temp_str}, RAM: {ram_str}")
            
        except Exception as e:
            print(f"Error in monitoring loop: {e}")
        
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    try:
        monitor()
    except KeyboardInterrupt:
        print("\nSentinel Monitor stopped by user.")
    except Exception as e:
        print(f"Fatal error: {e}")
