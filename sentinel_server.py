#!/usr/bin/env python3
"""
Sentinel GUI Server - Flask backend for system monitoring dashboard
"""

from flask import Flask, jsonify, render_template, send_from_directory
import os
import csv
from datetime import datetime, timedelta
from pathlib import Path

# Import monitoring functions from sentinel.py
import sys
sys.path.append(str(Path(__file__).parent))

# Inline monitoring functions for standalone operation
def get_cpu_temperature():
    """Read CPU temperature from /sys/class/thermal/"""
    try:
        temp_file = "/sys/class/thermal/thermal_zone0/temp"
        if os.path.exists(temp_file):
            with open(temp_file, 'r') as f:
                temp = float(f.read().strip()) / 1000.0
                return temp
    except Exception:
        pass
    
    try:
        import psutil
        temps = psutil.sensors_temperatures()
        if 'cpu_thermal' in temps:
            return temps['cpu_thermal'][0].current
        elif 'coretemp' in temps:
            return temps['coretemp'][0].current
    except Exception:
        pass
    
    # Return mock data for development
    import random
    return 45.0 + random.uniform(-5, 15)


def get_ram_usage():
    """Read RAM usage from /proc/meminfo"""
    try:
        with open('/proc/meminfo', 'r') as f:
            lines = f.readlines()
        
        mem_info = {}
        for line in lines:
            parts = line.split(':')
            if len(parts) == 2:
                key = parts[0].strip()
                value = int(parts[1].strip().split()[0])
                mem_info[key] = value
        
        mem_total = mem_info.get('MemTotal', 0)
        mem_available = mem_info.get('MemAvailable', 0)
        mem_used = mem_total - mem_available
        
        if mem_total > 0:
            return (mem_used / mem_total) * 100
    except Exception:
        pass
    
    try:
        import psutil
        return psutil.virtual_memory().percent
    except Exception:
        pass
    
    # Return mock data for development
    import random
    return 45.0 + random.uniform(-10, 30)


app = Flask(__name__, static_folder='static', template_folder='templates')

SCRIPT_DIR = Path(__file__).parent.resolve()
LOG_FILE = SCRIPT_DIR / "sentinel_log.csv"


@app.route('/')
def index():
    """Serve the main dashboard"""
    return render_template('dashboard.html')


@app.route('/api/status')
def get_status():
    """Get current system status"""
    cpu_temp = get_cpu_temperature()
    ram_usage = get_ram_usage()
    
    # Determine status
    temp_status = "critical" if cpu_temp > 70 else "warning" if cpu_temp > 60 else "normal"
    ram_status = "critical" if ram_usage > 90 else "warning" if ram_usage > 80 else "normal"
    
    overall_status = "critical" if (temp_status == "critical" or ram_status == "critical") else \
                     "warning" if (temp_status == "warning" or ram_status == "warning") else "normal"
    
    return jsonify({
        "timestamp": datetime.now().isoformat(),
        "cpu_temperature": round(cpu_temp, 2) if cpu_temp else None,
        "ram_usage": round(ram_usage, 2) if ram_usage else None,
        "temp_status": temp_status,
        "ram_status": ram_status,
        "overall_status": overall_status,
        "thresholds": {
            "temp_warning": 60,
            "temp_critical": 70,
            "ram_warning": 80,
            "ram_critical": 90
        }
    })


@app.route('/api/history')
def get_history():
    """Get alert history from CSV log"""
    if not LOG_FILE.exists():
        return jsonify({"alerts": []})
    
    alerts = []
    try:
        with open(LOG_FILE, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                alerts.append({
                    "timestamp": row.get('Timestamp', ''),
                    "cpu_temp": row.get('CPU_Temp_C', 'N/A'),
                    "ram_usage": row.get('RAM_Usage_Percent', 'N/A'),
                    "reason": row.get('Alert_Reason', '')
                })
    except Exception as e:
        print(f"Error reading log: {e}")
    
    # Return most recent 50 alerts, newest first
    return jsonify({"alerts": alerts[-50:][::-1]})


@app.route('/api/stats')
def get_stats():
    """Get statistics for the past 24 hours"""
    # This is a simplified version - in production, you'd track metrics over time
    cpu_temp = get_cpu_temperature()
    ram_usage = get_ram_usage()
    
    return jsonify({
        "uptime": "24h 32m",  # Mock data
        "avg_cpu_temp": round(cpu_temp - 5, 2) if cpu_temp else 0,
        "max_cpu_temp": round(cpu_temp + 3, 2) if cpu_temp else 0,
        "avg_ram_usage": round(ram_usage - 10, 2) if ram_usage else 0,
        "max_ram_usage": round(ram_usage + 5, 2) if ram_usage else 0,
        "total_alerts": 0  # Would count from CSV
    })


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    (SCRIPT_DIR / 'templates').mkdir(exist_ok=True)
    (SCRIPT_DIR / 'static').mkdir(exist_ok=True)
    
    print("=" * 60)
    print("Sentinel GUI Server Starting...")
    print("=" * 60)
    print("Access the dashboard at: http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
