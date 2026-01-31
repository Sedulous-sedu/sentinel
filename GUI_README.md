# Sentinel GUI - Holographic System Monitor 🛡️

A **state-of-the-art**, **futuristic web dashboard** for monitoring Raspberry Pi CPU temperature and RAM usage with stunning 3D holographic effects, smooth animations, and a premium blue dark theme.

![Version](https://img.shields.io/badge/version-2.0-00d4ff)
![Python](https://img.shields.io/badge/python-3.x-0066ff)
![Flask](https://img.shields.io/badge/Flask-3.x-00ffff)

## ✨ Features

### 🎨 Visual Excellence
- **3D Holographic Sphere**: Rotating rings with real-time status visualization
- **Animated Progress Bars**: Shimmer effects and particle systems
- **Glassmorphism UI**: Modern backdrop blur with neon glows
- **Smooth Animations**: 60 FPS transitions and number animations
- **Dark Mode**: Premium blue color palette optimized for extended viewing

### 📊 Real-Time Monitoring
- **CPU Temperature**: Live readings with color-coded status
- **RAM Usage**: Memory consumption tracking
- **Alert History**: Last 50 system alerts with timestamps
- **System Statistics**: Uptime, averages, and alert counts
- **Auto-Refresh**: Updates every 5 seconds

### 🎭 Dynamic Status Indicators
- **Normal**: Green glow - system running optimally
- **Warning**: Orange pulse - thresholds approaching
- **Critical**: Red flash - immediate attention required

## 🚀 Quick Start

### Installation

```bash
# 1. Install Flask
pip3 install flask

# 2. Run the server
cd ~/sentinel
python3 sentinel_server.py

# 3. Access the dashboard
# Open browser: http://localhost:5000
# From another device: http://[raspberry-pi-ip]:5000
```

### Auto-Start with Systemd

```bash
# Copy service file
sudo cp sentinel-gui.service /etc/systemd/system/

# Enable and start
sudo systemctl daemon-reload
sudo systemctl enable sentinel-gui.service
sudo systemctl start sentinel-gui.service

# Check status
sudo systemctl status sentinel-gui.service
```

## 📁 File Structure

```
~/sentinel/
├── sentinel.py              # CLI monitoring script
├── sentinel_server.py       # Flask web server
├── sentinel.service         # CLI systemd service
├── sentinel-gui.service     # GUI systemd service
├── templates/
│   └── dashboard.html       # Main dashboard HTML
├── static/
│   ├── dashboard.css        # Futuristic styles
│   └── dashboard.js         # Interactive controller
└── sentinel_log.csv         # Alert log (auto-created)
```

## 🎮 Usage

### Web Dashboard

Navigate to `http://localhost:5000` to access:

1. **Live Metrics**: Real-time CPU temp and RAM usage
2. **3D Status Sphere**: Visual system health indicator
3. **Statistics Panel**: System uptime and averages
4. **Alert Log**: Scrollable history of all alerts

### API Endpoints

```bash
# Current system status
curl http://localhost:5000/api/status

# Alert history
curl http://localhost:5000/api/history

# System statistics
curl http://localhost:5000/api/stats
```

### Running Both Services

```bash
# Enable CLI monitor (logs to CSV)
sudo systemctl enable sentinel.service
sudo systemctl start sentinel.service

# Enable GUI dashboard (web interface)
sudo systemctl enable sentinel-gui.service
sudo systemctl start sentinel-gui.service
```

## 🎨 UI Components

### Metric Cards
- **Holographic icons** with floating animations
- **Large animated numbers** with glow effects
- **Progress bars** with shimmer and particles
- **Threshold indicators** for warning/critical levels

### 3D Visualization
- **Rotating sphere** with multiple ring orbits
- **Breathing core** that pulses with system status
- **Particle field** animation
- **Color transitions** based on system health

### Alert System
- **Slide-in animations** for new alerts
- **Color-coded borders**: Orange (warning), Red (critical)
- **Detailed metrics** per alert entry
- **Auto-scroll** to latest alerts

## ⚙️ Configuration

Edit `sentinel_server.py` to customize:

```python
# Server settings
app.run(host='0.0.0.0', port=5000, debug=False)
```

Edit `static/dashboard.js` to customize:

```javascript
this.updateInterval = 5000; // Update frequency in ms
```

## 🔧 Troubleshooting

### Port Already in Use

```bash
# Find process using port 5000
sudo lsof -i :5000

# Kill the process or change port in sentinel_server.py
```

### Dashboard Not Updating

```bash
# Check if sentinel.service is running (creates logs)
sudo systemctl status sentinel.service

# Check browser console for errors (F12)
```

### Python Dependencies

```bash
# Install Flask
pip3 install flask

# Optional: Install psutil for better compatibility
pip3 install psutil
```

## 🌐 Access from Other Devices

1. Find your Raspberry Pi's IP address:
```bash
hostname -I
```

2. Access from any device on the same network:
```
http://[raspberry-pi-ip]:5000
```

3. **Optional**: Set up port forwarding on your router to access remotely

## 🛡️ Security Notes

- Default configuration binds to `0.0.0.0` (all interfaces)
- For production, consider using a reverse proxy (Nginx)
- Add authentication for external access
- Use HTTPS for secure connections

## 🎯 Performance

- **CPU Usage**: ~5-10% (with 20% quota limit)
- **Memory**: ~30-50MB (with 100MB limit)
- **Network**: Minimal (~1KB/request)
- **Refresh Rate**: 5 seconds (adjustable)

## 📱 Responsive Design

The dashboard is fully responsive and works on:
- 🖥️ Desktop browsers
- 💻 Laptops
- 📱 Tablets
- 📱 Mobile phones

## 🎨 Design Credits

**Color Palette**:
- Primary Blue: `#00d4ff`
- Secondary Blue: `#0066ff`
- Accent Cyan: `#00ffff`
- Neon Blue: `#00f0ff`

**Fonts**:
- Headers: **Orbitron** (Google Fonts)
- Body: **Rajdhani** (Google Fonts)

**Effects**:
- Glassmorphism with backdrop blur
- CSS 3D transforms and animations
- Particle systems with pure CSS
- Keyframe animations at 60 FPS

## 📄 License

This is a system administration utility. Modify and use as needed.

## 🤝 Contributing

Enhance the dashboard with:
- Additional metrics (disk usage, network stats)
- More theme options
- Data export features
- Mobile app support
- Email/SMS alerts

---

**Built with ❤️ for Raspberry Pi enthusiasts**

*Experience the future of system monitoring* ✨
