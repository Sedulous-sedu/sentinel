// ========================================
// SENTINEL - Dashboard Controller
// ========================================

class SentinelDashboard {
    constructor() {
        this.updateInterval = 5000; // 5 seconds
        this.init();
    }

    init() {
        console.log('🛡️ Sentinel Dashboard Initialized');
        this.updateData();
        this.startAutoUpdate();
        this.initParticles();
    }

    // ========================================
    // DATA FETCHING
    // ========================================

    async updateData() {
        try {
            await Promise.all([
                this.updateStatus(),
                this.updateHistory(),
                this.updateStats()
            ]);
            this.updateLastRefresh();
        } catch (error) {
            console.error('Error updating dashboard:', error);
        }
    }

    async updateStatus() {
        try {
            const response = await fetch('/api/status');
            const data = await response.json();
            
            // Update temperature
            this.updateMetric('cpuTemp', data.cpu_temperature, data.temp_status, 'tempCard', 'tempBar', 100);
            
            // Update RAM
            this.updateMetric('ramUsage', data.ram_usage, data.ram_status, 'ramCard', 'ramBar', 100);
            
            // Update overall status
            this.updateOverallStatus(data.overall_status);
            
            // Update holographic sphere
            this.updateSphere(data.overall_status);
            
        } catch (error) {
            console.error('Error fetching status:', error);
        }
    }

    async updateHistory() {
        try {
            const response = await fetch('/api/history');
            const data = await response.json();
            
            const alertLog = document.getElementById('alertLog');
            
            if (data.alerts && data.alerts.length > 0) {
                alertLog.innerHTML = data.alerts.slice(0, 10).map(alert => `
                    <div class="alert-item ${this.getAlertClass(alert.reason)}">
                        <div class="alert-timestamp">${alert.timestamp}</div>
                        <div class="alert-reason">${alert.reason}</div>
                        <div class="alert-metrics">
                            <span>🌡️ ${alert.cpu_temp}°C</span>
                            <span>💾 ${alert.ram_usage}%</span>
                        </div>
                    </div>
                `).join('');
            } else {
                alertLog.innerHTML = '<div class="no-alerts">✓ System Running Optimally</div>';
            }
        } catch (error) {
            console.error('Error fetching history:', error);
        }
    }

    async updateStats() {
        try {
            const response = await fetch('/api/stats');
            const data = await response.json();
            
            document.getElementById('uptime').textContent = data.uptime || '--';
            document.getElementById('avgTemp').textContent = data.avg_cpu_temp ? `${data.avg_cpu_temp}°C` : '--';
            document.getElementById('avgRam').textContent = data.avg_ram_usage ? `${data.avg_ram_usage}%` : '--';
            document.getElementById('totalAlerts').textContent = data.total_alerts || '0';
        } catch (error) {
            console.error('Error fetching stats:', error);
        }
    }

    // ========================================
    // UI UPDATES
    // ========================================

    updateMetric(elementId, value, status, cardId, barId, maxValue) {
        const element = document.getElementById(elementId);
        const card = document.getElementById(cardId);
        const bar = document.getElementById(barId);
        
        if (element && value !== null) {
            // Animate number change
            this.animateNumber(element, parseFloat(element.textContent) || 0, value);
            
            // Update card status
            card.className = `metric-card card-3d ${status}`;
            
            // Update progress bar
            const percentage = (value / maxValue) * 100;
            bar.style.width = `${Math.min(percentage, 100)}%`;
        }
    }

    animateNumber(element, start, end, duration = 1000) {
        const range = end - start;
        const startTime = performance.now();
        
        const step = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // Easing function
            const easeOutCubic = 1 - Math.pow(1 - progress, 3);
            const current = start + (range * easeOutCubic);
            
            element.textContent = current.toFixed(2);
            
            if (progress < 1) {
                requestAnimationFrame(step);
            }
        };
        
        requestAnimationFrame(step);
    }

    updateOverallStatus(status) {
        const badge = document.getElementById('overallStatus');
        const statusText = badge.querySelector('.status-text');
        
        badge.className = `status-badge ${status}`;
        
        const statusMessages = {
            'normal': 'SYSTEM OPTIMAL',
            'warning': 'WARNING DETECTED',
            'critical': 'CRITICAL ALERT'
        };
        
        statusText.textContent = statusMessages[status] || 'INITIALIZING';
    }

    updateSphere(status) {
        const sphere = document.getElementById('statusSphere');
        sphere.className = `holographic-sphere ${status}`;
    }

    updateLastRefresh() {
        const now = new Date();
        const timeString = now.toLocaleTimeString('en-US', { 
            hour12: false, 
            hour: '2-digit', 
            minute: '2-digit', 
            second: '2-digit' 
        });
        document.getElementById('lastUpdate').textContent = timeString;
    }

    getAlertClass(reason) {
        if (reason.toLowerCase().includes('critical')) {
            return 'critical';
        }
        return 'warning';
    }

    // ========================================
    // PARTICLE EFFECTS
    // ========================================

    initParticles() {
        this.createParticles('tempParticles', 20);
        this.createParticles('ramParticles', 20);
    }

    createParticles(containerId, count) {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        for (let i = 0; i < count; i++) {
            const particle = document.createElement('div');
            particle.style.cssText = `
                position: absolute;
                width: 3px;
                height: 3px;
                background: rgba(0, 255, 255, 0.6);
                border-radius: 50%;
                top: 50%;
                left: ${Math.random() * 100}%;
                animation: particleFloat ${2 + Math.random() * 3}s ease-in-out infinite;
                animation-delay: ${Math.random() * 2}s;
                box-shadow: 0 0 10px rgba(0, 255, 255, 0.8);
            `;
            container.appendChild(particle);
        }
    }

    // ========================================
    // AUTO-UPDATE
    // ========================================

    startAutoUpdate() {
        setInterval(() => {
            this.updateData();
        }, this.updateInterval);
    }
}

// ========================================
// ADDITIONAL CSS ANIMATIONS (injected)
// ========================================

const style = document.createElement('style');
style.textContent = `
    @keyframes particleFloat {
        0%, 100% {
            transform: translateY(0) translateX(0);
            opacity: 0;
        }
        10% {
            opacity: 1;
        }
        50% {
            transform: translateY(-20px) translateX(${Math.random() * 20 - 10}px);
            opacity: 1;
        }
        90% {
            opacity: 1;
        }
    }
`;
document.head.appendChild(style);

// ========================================
// INITIALIZE ON LOAD
// ========================================

document.addEventListener('DOMContentLoaded', () => {
    window.sentinelDashboard = new SentinelDashboard();
});

// ========================================
// EASTER EGG: Console Art
// ========================================

console.log(`
%c
███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗     
██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     
███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     
╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     
███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝
                                                                  
    System Monitor v2.0 - Holographic Edition
    Status: ACTIVE | Mode: REAL-TIME | Refresh: 5s
`, 'color: #00d4ff; font-weight: bold;');
