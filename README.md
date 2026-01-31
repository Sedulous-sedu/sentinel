# 🛡️ SENTINEL - Raspberry Pi System Monitor

<div align="center">

![Version](https://img.shields.io/badge/version-2.0-00d4ff)
![Python](https://img.shields.io/badge/python-3.x-0066ff)
![Flask](https://img.shields.io/badge/Flask-3.x-00ffff)
![License](https://img.shields.io/badge/license-MIT-green)

**A state-of-the-art system monitoring solution for Raspberry Pi**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-preview) • [Documentation](#-documentation)

</div>

---

## 🌟 Overview

Sentinel is a dual-mode monitoring system for Raspberry Pi that tracks **CPU temperature** and **RAM usage**, featuring both a lightweight CLI monitor and a stunning futuristic web dashboard with 3D holographic effects.

## ✨ Features

### 📊 CLI Monitor
- ✅ Real-time CPU temperature monitoring (`/sys/class/thermal/`)
- ✅ RAM usage tracking (`/proc/meminfo`)
- ✅ Configurable thresholds (60°C, 80% RAM)
- ✅ CSV logging with timestamps
- ✅ Systemd service with auto-restart
- ✅ Resource limits (CPU 10%, Memory 50MB)

### 🎨 Web Dashboard
- ✨ **3D Holographic Interface** with rotating orbital rings
- ✨ **Glassmorphism UI** with neon blue glow effects
- ✨ **Real-time Updates** every 5 seconds
- ✨ **Animated Progress Bars** with shimmer and particles
- ✨ **Dynamic Status Indicators** (green/orange/red)
- ✨ **Alert History** with slide-in animations
- ✨ **REST API** for external integrations
- ✨ **Responsive Design** for desktop and mobile

## 🎯 Preview

<div align="center">
  <img src="docs/preview.png" alt="Sentinel Dashboard" width="800"/>
  <p><em>Futuristic holographic dashboard with 3D effects and real-time monitoring</em></p>
</div>

## 🚀 Quick Start

### Option A: CLI Monitor Only

```bash
# 1. Clone the repository
git clone https://github.com/Sedulous-sedu/sentinel.git
cd sentinel

# 2. Run the monitor
python3 sentinel.py

# 3. Install as systemd service
sudo cp sentinel.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable sentinel.service
sudo systemctl start sentinel.service
```

### Option B: Web Dashboard

```bash
# 1. Clone the repository
git clone https://github.com/Sedulous-sedu/sentinel.git
cd sentinel

# 2. Run the setup script
./setup_gui.sh

# 3. Activate virtual environment
source venv/bin/activate

# 4. Start the server
python3 sentinel_server.py

# 5. Open browser
# Navigate to: http://localhost:5000
```

### Option C: Both (Recommended)

```bash
# Install both CLI service and Web dashboard
sudo systemctl enable sentinel.service sentinel-gui.service
sudo systemctl start sentinel.service sentinel-gui.service

# Access dashboard at: http://[raspberry-pi-ip]:5000
```

## 📦 Installation

### Prerequisites

- Raspberry Pi (any model with Raspberry Pi OS)
- Python 3.7+
- Flask (for web dashboard)

### Detailed Installation

#### On Raspberry Pi

```bash
# 1. Update system
sudo apt update && sudo apt upgrade -y

# 2. Install Flask (for GUI)
sudo apt install python3-flask

# 3. Clone repository
cd ~
git clone https://github.com/Sedulous-sedu/sentinel.git
cd sentinel

# 4. Make scripts executable
chmod +x sentinel.py setup_gui.sh

# 5. Install systemd services
sudo cp sentinel.service sentinel-gui.service /etc/systemd/system/
sudo systemctl daemon-reload

# 6. Enable and start services
sudo systemctl enable sentinel.service sentinel-gui.service
sudo systemctl start sentinel.service sentinel-gui.service

# 7. Verify services are running
sudo systemctl status sentinel.service
sudo systemctl status sentinel-gui.service
```

#### On Mac/Linux (Development)

```bash
# 1. Clone repository
git clone https://github.com/Sedulous-sedu/sentinel.git
cd sentinel

# 2. Run setup script
./setup_gui.sh

# 3. Activate virtual environment
source venv/bin/activate

# 4. Start server
python3 sentinel_server.py
```

## 🎮 Usage

### CLI Monitor

```bash
# Run manually
python3 sentinel.py

# View logs
cat sentinel_log.csv

# Manage service
sudo systemctl start sentinel.service
sudo systemctl stop sentinel.service
sudo systemctl restart sentinel.service
sudo systemctl status sentinel.service
```

### Web Dashboard

```bash
# Start server
python3 sentinel_server.py

# Access dashboard
# Local: http://localhost:5000
# Remote: http://[raspberry-pi-ip]:5000

# View service logs
sudo journalctl -u sentinel-gui.service -f
```

### API Endpoints

```bash
# Get current status
curl http://localhost:5000/api/status

# Get alert history
curl http://localhost:5000/api/history

# Get system statistics
curl http://localhost:5000/api/stats
```

## ⚙️ Configuration

### Modify Thresholds

Edit `sentinel.py`:
```python
CHECK_INTERVAL = 60  # Check every 60 seconds
TEMP_THRESHOLD = 60  # Alert if temp > 60°C
RAM_THRESHOLD = 80   # Alert if RAM > 80%
```

### Change Update Frequency

Edit `static/dashboard.js`:
```javascript
this.updateInterval = 5000; // Update every 5 seconds
```

### Customize Colors

Edit `static/dashboard.css`:
```css
:root {
    --primary-blue: #00d4ff;
    --secondary-blue: #0066ff;
    --accent-cyan: #00ffff;
}
```

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Raspberry Pi                          │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  sentinel.py ──► /sys/class/thermal/ ──► sentinel_log.csv│
│       │                                                   │
│       └──► /proc/meminfo                                 │
│                                                           │
│  sentinel_server.py ──► Flask API ──► JSON Data          │
│       │                                                   │
│       └──► Templates ──► HTML Dashboard                  │
│                                                           │
└─────────────────────────────────────────────────────────┘
                         │
                         ▼
                   User Browser
              http://pi-ip:5000
```

## 📁 Project Structure

```
sentinel/
├── sentinel.py              # CLI monitoring script
├── sentinel_server.py       # Flask web server
├── sentinel.service         # CLI systemd service
├── sentinel-gui.service     # GUI systemd service
├── setup_gui.sh            # Quick setup script
├── README.md               # This file
├── GUI_README.md           # Detailed GUI documentation
├── templates/
│   └── dashboard.html      # Dashboard UI
├── static/
│   ├── dashboard.css       # Futuristic styles
│   └── dashboard.js        # Interactive controller
└── docs/
    └── preview.png         # Dashboard screenshot
```

## 🎨 Design System

### Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Primary Blue | `#00d4ff` | Main accents, glows |
| Secondary Blue | `#0066ff` | Gradients, elements |
| Accent Cyan | `#00ffff` | Highlights, particles |
| Status Green | `#00ff88` | Normal status |
| Status Orange | `#ffaa00` | Warning status |
| Status Red | `#ff0055` | Critical status |

### Typography

- **Headers**: Orbitron (Google Fonts)
- **Body**: Rajdhani (Google Fonts)

## 📈 Performance

| Metric | CLI Monitor | GUI Server |
|--------|-------------|------------|
| CPU Usage | ~2-5% | ~5-10% |
| Memory | <50MB | <100MB |
| Update Rate | 60s | 5s |
| Port | N/A | 5000 |

## 🔒 Security

- ✅ Non-root execution (runs as `pi` user)
- ✅ Resource limits enforced
- ✅ Low process priority (nice=19)
- ⚠️ **Recommended**: Add authentication for remote access
- ⚠️ **Recommended**: Use reverse proxy (Nginx) with HTTPS

## 🛠️ Troubleshooting

### Service won't start

```bash
# Check for errors
sudo journalctl -u sentinel.service -n 50

# Verify Python path
which python3

# Check permissions
ls -la ~/sentinel/sentinel.py
```

### Dashboard not loading

```bash
# Check if Flask is installed
python3 -c "import flask; print(flask.__version__)"

# Check if port 5000 is in use
sudo lsof -i :5000

# View server logs
sudo journalctl -u sentinel-gui.service -f
```

### Temperature reading fails

```bash
# Install psutil for fallback
pip3 install psutil

# Check thermal zone
cat /sys/class/thermal/thermal_zone0/temp
```

## 📚 Documentation

- [CLI Monitor Documentation](README.md#cli-monitor)
- [GUI Dashboard Documentation](GUI_README.md)
- [API Reference](GUI_README.md#api-endpoints)

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- 📊 Add disk usage monitoring
- 🌐 Network traffic statistics
- 📧 Email/SMS alert notifications
- 📱 Mobile app (React Native)
- 📈 Historical charts (Chart.js)
- 🎨 Theme customization options

## 📄 License

MIT License - feel free to use and modify for your projects!

## 🙏 Acknowledgments

- Built for Raspberry Pi enthusiasts
- Inspired by futuristic sci-fi interfaces
- Powered by Flask and pure CSS animations

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/Sedulous-sedu/sentinel/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Sedulous-sedu/sentinel/discussions)

---

<div align="center">

**Built with ❤️ for the Raspberry Pi community**

⭐ Star this repo if you find it useful!

</div>
