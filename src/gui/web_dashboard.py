"""
Web Dashboard Module

Web-based dashboard for remote monitoring and control.
"""

import json
import threading
import webbrowser
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
import base64
import io

try:
    from flask import Flask, render_template_string, jsonify, request, send_from_directory
    from flask_socketio import SocketIO, emit
    FLASK_AVAILABLE = True
except ImportError as e:
    FLASK_AVAILABLE = False
    FLASK_ERROR = str(e)

try:
    from src.utils.logger import get_logger
except ImportError:
    from utils.logger import get_logger

logger = get_logger(__name__)

class WebDashboard:
    """Web-based dashboard for CodePulse Monitor."""
    
    def __init__(self, host: str = '127.0.0.1', port: int = 8080):
        """Initialize web dashboard."""
        self.host = host
        self.port = port
        self.app = None
        self.socketio = None
        self.server_thread = None
        self.running = False
        
        # Data stores
        self.metrics_data = []
        self.process_data = {}
        self.file_changes = []
        self.alerts = []
        
        if FLASK_AVAILABLE:
            self._setup_flask_app()
    
    def _setup_flask_app(self):
        """Setup Flask application."""
        try:
            self.app = Flask(__name__)
            self.app.config['SECRET_KEY'] = 'codepulse_monitor_secret'
            
            # Initialize SocketIO with error handling
            self.socketio = SocketIO(
                self.app, 
                cors_allowed_origins="*",
                logger=False,
                engineio_logger=False
            )
            
            # Suppress Flask logging
            import logging
            werkzeug_logger = logging.getLogger('werkzeug')
            werkzeug_logger.setLevel(logging.ERROR)
            
            # Register routes with error handling
            self.app.route('/')(self._dashboard_home)
            self.app.route('/api/metrics')(self._api_metrics)
            self.app.route('/api/processes')(self._api_processes)
            self.app.route('/api/files')(self._api_files)
            self.app.route('/api/alerts')(self._api_alerts)
            self.app.route('/api/system')(self._api_system)
            self.app.route('/api/control/<action>', methods=['POST'])(self._api_control)
            
            # Socket.IO events
            self.socketio.on('connect')(self._on_connect)
            self.socketio.on('disconnect')(self._on_disconnect)
            self.socketio.on('request_data')(self._on_request_data)
            
            logger.debug("Flask app setup completed successfully")
            
        except Exception as e:
            logger.error(f"Failed to setup Flask app: {e}")
            self.app = None
            self.socketio = None
    
    def start_server(self):
        """Start the web dashboard server."""
        if not FLASK_AVAILABLE:
            error_msg = f"Flask not available: {FLASK_ERROR if 'FLASK_ERROR' in globals() else 'Flask and flask-socketio are required'}"
            logger.error(error_msg)
            logger.error("Install with: pip install flask flask-socketio")
            return False
        
        if self.app is None or self.socketio is None:
            logger.error("Flask app not properly initialized")
            return False
        
        if self.running:
            logger.warning("Web dashboard is already running")
            return True
        
        # Check if port is available
        import socket
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind((self.host, self.port))
        except OSError:
            logger.error(f"Port {self.port} is already in use. Try a different port.")
            return False
        
        try:
            logger.info(f"Starting web dashboard on {self.host}:{self.port}...")
            self.server_thread = threading.Thread(
                target=self._run_server,
                daemon=True
            )
            self.server_thread.start()
            self.running = True
            
            logger.info(f"Web dashboard started at http://{self.host}:{self.port}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to start web dashboard: {e}")
            import traceback
            logger.debug(f"Traceback: {traceback.format_exc()}")
            return False
    
    def stop_server(self):
        """Stop the web dashboard server."""
        self.running = False
        logger.info("Web dashboard stopped")
    
    def _run_server(self):
        """Run the Flask server."""
        try:
            logger.debug("Starting SocketIO server...")
            self.socketio.run(
                self.app,
                host=self.host,
                port=self.port,
                debug=False,
                use_reloader=False,
                log_output=False,
                allow_unsafe_werkzeug=True
            )
        except OSError as e:
            if "address already in use" in str(e).lower():
                logger.error(f"Port {self.port} is already in use")
            else:
                logger.error(f"Network error starting web dashboard: {e}")
            self.running = False
        except ImportError as e:
            logger.error(f"Missing dependency for web dashboard: {e}")
            self.running = False
        except Exception as e:
            logger.error(f"Web dashboard server error: {e}")
            import traceback
            logger.debug(f"Server error traceback: {traceback.format_exc()}")
            self.running = False
    
    def open_dashboard(self):
        """Open the dashboard in the default web browser."""
        if self.running:
            url = f"http://{self.host}:{self.port}"
            webbrowser.open(url)
            logger.info(f"Opening dashboard: {url}")
        else:
            logger.warning("Dashboard is not running")
    
    def update_metrics(self, metrics: Dict[str, Any]):
        """Update metrics data."""
        metrics['timestamp'] = datetime.now().isoformat()
        self.metrics_data.append(metrics)
        
        # Keep only recent data
        if len(self.metrics_data) > 1000:
            self.metrics_data = self.metrics_data[-500:]
        
        # Emit to connected clients
        if self.socketio:
            self.socketio.emit('metrics_update', metrics)
    
    def update_processes(self, processes: Dict[str, Any]):
        """Update process data."""
        self.process_data = processes
        if self.socketio:
            self.socketio.emit('processes_update', processes)
    
    def add_file_change(self, filepath: str, event_type: str):
        """Add file change event."""
        change = {
            'filepath': filepath,
            'event_type': event_type,
            'timestamp': datetime.now().isoformat()
        }
        self.file_changes.append(change)
        
        # Keep only recent changes
        if len(self.file_changes) > 500:
            self.file_changes = self.file_changes[-250:]
        
        if self.socketio:
            self.socketio.emit('file_change', change)
    
    def add_alert(self, alert: Dict[str, Any]):
        """Add alert."""
        alert['timestamp'] = datetime.now().isoformat()
        self.alerts.append(alert)
        
        # Keep only recent alerts
        if len(self.alerts) > 100:
            self.alerts = self.alerts[-50:]
        
        if self.socketio:
            self.socketio.emit('alert', alert)
    
    # Flask route handlers
    def _dashboard_home(self):
        """Dashboard home page."""
        return render_template_string(self._get_dashboard_template())
    
    def _api_metrics(self):
        """Metrics API endpoint."""
        limit = request.args.get('limit', 100, type=int)
        return jsonify(self.metrics_data[-limit:])
    
    def _api_processes(self):
        """Processes API endpoint."""
        return jsonify(self.process_data)
    
    def _api_files(self):
        """File changes API endpoint."""
        limit = request.args.get('limit', 50, type=int)
        return jsonify(self.file_changes[-limit:])
    
    def _api_alerts(self):
        """Alerts API endpoint."""
        return jsonify(self.alerts)
    
    def _api_system(self):
        """System information API endpoint."""
        try:
            import psutil
            system_info = {
                'cpu_count': psutil.cpu_count(),
                'memory_total': psutil.virtual_memory().total,
                'disk_usage': dict(psutil.disk_usage('/')),
                'boot_time': psutil.boot_time(),
                'platform': psutil.LINUX or psutil.WINDOWS or psutil.MACOS
            }
        except ImportError:
            system_info = {'error': 'psutil not available'}
        
        return jsonify(system_info)
    
    def _api_control(self, action):
        """Control API endpoint."""
        try:
            data = request.get_json() or {}
            
            if action == 'restart_process':
                process_id = data.get('process_id')
                # Implement process restart logic
                return jsonify({'success': True, 'message': f'Process {process_id} restart requested'})
            
            elif action == 'stop_process':
                process_id = data.get('process_id')
                # Implement process stop logic
                return jsonify({'success': True, 'message': f'Process {process_id} stop requested'})
            
            elif action == 'clear_alerts':
                self.alerts.clear()
                return jsonify({'success': True, 'message': 'Alerts cleared'})
            
            else:
                return jsonify({'success': False, 'message': f'Unknown action: {action}'})
        
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)})
    
    # Socket.IO event handlers
    def _on_connect(self):
        """Handle client connection."""
        logger.debug("Dashboard client connected")
        emit('connected', {'message': 'Connected to CodePulse Monitor'})
    
    def _on_disconnect(self):
        """Handle client disconnection."""
        logger.debug("Dashboard client disconnected")
    
    def _on_request_data(self, data):
        """Handle data request."""
        data_type = data.get('type', 'all')
        
        if data_type == 'metrics' or data_type == 'all':
            emit('metrics_data', self.metrics_data[-100:])
        
        if data_type == 'processes' or data_type == 'all':
            emit('processes_data', self.process_data)
        
        if data_type == 'files' or data_type == 'all':
            emit('files_data', self.file_changes[-50:])
        
        if data_type == 'alerts' or data_type == 'all':
            emit('alerts_data', self.alerts)
    
    def _get_dashboard_template(self) -> str:
        """Get the dashboard HTML template."""
        return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CodePulse Monitor Dashboard</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.4/socket.io.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            text-align: center;
            color: white;
            margin-bottom: 30px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .status {
            display: inline-block;
            padding: 5px 15px;
            background: rgba(255,255,255,0.2);
            border-radius: 20px;
            font-size: 0.9em;
        }
        
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.2s ease;
        }
        
        .card:hover {
            transform: translateY(-2px);
        }
        
        .card h3 {
            color: #4a5568;
            margin-bottom: 15px;
            font-size: 1.2em;
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 10px;
        }
        
        .metric {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
            padding: 8px 0;
            border-bottom: 1px solid #f7fafc;
        }
        
        .metric:last-child {
            border-bottom: none;
        }
        
        .metric-label {
            font-weight: 500;
            color: #4a5568;
        }
        
        .metric-value {
            font-weight: 600;
            color: #2d3748;
        }
        
        .chart-container {
            position: relative;
            height: 200px;
            margin-top: 15px;
        }
        
        .process-list {
            max-height: 300px;
            overflow-y: auto;
        }
        
        .process-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px;
            margin-bottom: 5px;
            background: #f7fafc;
            border-radius: 5px;
            border-left: 4px solid #48bb78;
        }
        
        .process-name {
            font-weight: 600;
            color: #2d3748;
        }
        
        .process-stats {
            font-size: 0.9em;
            color: #718096;
        }
        
        .alert {
            padding: 10px;
            margin-bottom: 10px;
            border-radius: 5px;
            border-left: 4px solid;
        }
        
        .alert.warning {
            background: #fefcbf;
            border-color: #f6e05e;
            color: #744210;
        }
        
        .alert.error {
            background: #fed7d7;
            border-color: #fc8181;
            color: #742a2a;
        }
        
        .alert.info {
            background: #bee3f8;
            border-color: #63b3ed;
            color: #2a4365;
        }
        
        .file-change {
            display: flex;
            justify-content: space-between;
            padding: 8px;
            margin-bottom: 5px;
            background: #f7fafc;
            border-radius: 5px;
            font-size: 0.9em;
        }
        
        .file-path {
            font-family: monospace;
            color: #4a5568;
            word-break: break-all;
        }
        
        .event-type {
            background: #48bb78;
            color: white;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 0.8em;
        }
        
        .controls {
            text-align: center;
            margin-top: 30px;
        }
        
        .btn {
            display: inline-block;
            padding: 10px 20px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            margin: 0 10px;
            border: none;
            cursor: pointer;
            transition: background-color 0.2s ease;
        }
        
        .btn:hover {
            background: #5a67d8;
        }
        
        .btn.danger {
            background: #e53e3e;
        }
        
        .btn.danger:hover {
            background: #c53030;
        }
        
        @media (max-width: 768px) {
            .dashboard-grid {
                grid-template-columns: 1fr;
            }
            
            .header h1 {
                font-size: 2em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 CodePulse Monitor Dashboard</h1>
            <div class="status" id="connectionStatus">Connecting...</div>
        </div>
        
        <div class="dashboard-grid">
            <!-- System Metrics -->
            <div class="card">
                <h3>📊 System Metrics</h3>
                <div class="metric">
                    <span class="metric-label">CPU Usage</span>
                    <span class="metric-value" id="cpuUsage">0%</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Memory Usage</span>
                    <span class="metric-value" id="memoryUsage">0%</span>
                </div>
                <div class="metric">
                    <span class="metric-label">Active Processes</span>
                    <span class="metric-value" id="activeProcesses">0</span>
                </div>
                <div class="metric">
                    <span class="metric-label">File Changes</span>
                    <span class="metric-value" id="fileChanges">0</span>
                </div>
                <div class="chart-container">
                    <canvas id="metricsChart"></canvas>
                </div>
            </div>
            
            <!-- Active Processes -->
            <div class="card">
                <h3>⚙️ Active Processes</h3>
                <div class="process-list" id="processList">
                    <div class="process-item">
                        <div>
                            <div class="process-name">No processes running</div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Recent Alerts -->
            <div class="card">
                <h3>🚨 Recent Alerts</h3>
                <div id="alertsList">
                    <div class="alert info">
                        <strong>System Ready</strong><br>
                        Dashboard connected successfully
                    </div>
                </div>
            </div>
            
            <!-- File Changes -->
            <div class="card">
                <h3>📁 Recent File Changes</h3>
                <div id="fileChangesList" style="max-height: 250px; overflow-y: auto;">
                    <div class="file-change">
                        <span class="file-path">No recent changes</span>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="controls">
            <button class="btn" onclick="refreshData()">🔄 Refresh Data</button>
            <button class="btn" onclick="clearAlerts()">🗑️ Clear Alerts</button>
            <button class="btn danger" onclick="confirmAction('Emergency Stop')">🛑 Emergency Stop</button>
        </div>
    </div>

    <script>
        // Initialize Socket.IO connection
        const socket = io();
        
        // Chart setup
        const ctx = document.getElementById('metricsChart').getContext('2d');
        const metricsChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'CPU %',
                    data: [],
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    tension: 0.4
                }, {
                    label: 'Memory %',
                    data: [],
                    borderColor: '#48bb78',
                    backgroundColor: 'rgba(72, 187, 120, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                },
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                }
            }
        });
        
        // Socket event handlers
        socket.on('connect', function() {
            document.getElementById('connectionStatus').textContent = '✅ Connected';
            document.getElementById('connectionStatus').style.background = 'rgba(72, 187, 120, 0.3)';
            socket.emit('request_data', {type: 'all'});
        });
        
        socket.on('disconnect', function() {
            document.getElementById('connectionStatus').textContent = '❌ Disconnected';
            document.getElementById('connectionStatus').style.background = 'rgba(229, 62, 62, 0.3)';
        });
        
        socket.on('metrics_update', function(data) {
            updateMetrics(data);
        });
        
        socket.on('processes_update', function(data) {
            updateProcesses(data);
        });
        
        socket.on('file_change', function(data) {
            addFileChange(data);
        });
        
        socket.on('alert', function(data) {
            addAlert(data);
        });
        
        // Update functions
        function updateMetrics(data) {
            document.getElementById('cpuUsage').textContent = (data.cpu_usage || 0).toFixed(1) + '%';
            document.getElementById('memoryUsage').textContent = (data.memory_usage || 0).toFixed(1) + '%';
            document.getElementById('activeProcesses').textContent = data.active_processes || 0;
            document.getElementById('fileChanges').textContent = data.file_changes || 0;
            
            // Update chart
            const now = new Date().toLocaleTimeString();
            metricsChart.data.labels.push(now);
            metricsChart.data.datasets[0].data.push(data.cpu_usage || 0);
            metricsChart.data.datasets[1].data.push(data.memory_usage || 0);
            
            // Keep only last 20 data points
            if (metricsChart.data.labels.length > 20) {
                metricsChart.data.labels.shift();
                metricsChart.data.datasets[0].data.shift();
                metricsChart.data.datasets[1].data.shift();
            }
            
            metricsChart.update();
        }
        
        function updateProcesses(processes) {
            const processList = document.getElementById('processList');
            processList.innerHTML = '';
            
            if (Object.keys(processes).length === 0) {
                processList.innerHTML = '<div class="process-item"><div class="process-name">No processes running</div></div>';
                return;
            }
            
            for (const [pid, process] of Object.entries(processes)) {
                const processItem = document.createElement('div');
                processItem.className = 'process-item';
                processItem.innerHTML = `
                    <div>
                        <div class="process-name">${process.name || 'Unknown'}</div>
                        <div class="process-stats">PID: ${pid} | Status: ${process.status || 'Running'}</div>
                    </div>
                `;
                processList.appendChild(processItem);
            }
        }
        
        function addAlert(alert) {
            const alertsList = document.getElementById('alertsList');
            const alertElement = document.createElement('div');
            alertElement.className = `alert ${alert.severity || 'info'}`;
            alertElement.innerHTML = `
                <strong>${alert.type || 'Alert'}</strong><br>
                ${alert.message}
                <div style="font-size: 0.8em; margin-top: 5px; opacity: 0.7;">
                    ${new Date(alert.timestamp).toLocaleString()}
                </div>
            `;
            alertsList.insertBefore(alertElement, alertsList.firstChild);
            
            // Keep only last 10 alerts
            while (alertsList.children.length > 10) {
                alertsList.removeChild(alertsList.lastChild);
            }
        }
        
        function addFileChange(change) {
            const fileChangesList = document.getElementById('fileChangesList');
            const changeElement = document.createElement('div');
            changeElement.className = 'file-change';
            changeElement.innerHTML = `
                <span class="file-path">${change.filepath}</span>
                <span class="event-type">${change.event_type}</span>
            `;
            fileChangesList.insertBefore(changeElement, fileChangesList.firstChild);
            
            // Keep only last 20 changes
            while (fileChangesList.children.length > 20) {
                fileChangesList.removeChild(fileChangesList.lastChild);
            }
        }
        
        // Control functions
        function refreshData() {
            socket.emit('request_data', {type: 'all'});
        }
        
        function clearAlerts() {
            fetch('/api/control/clear_alerts', {method: 'POST'})
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        document.getElementById('alertsList').innerHTML = '';
                        addAlert({
                            type: 'System',
                            message: 'Alerts cleared',
                            severity: 'info',
                            timestamp: new Date().toISOString()
                        });
                    }
                });
        }
        
        function confirmAction(action) {
            if (confirm(`Are you sure you want to perform: ${action}?`)) {
                alert(`${action} functionality would be implemented here`);
            }
        }
        
        // Auto-refresh every 30 seconds
        setInterval(refreshData, 30000);
    </script>
</body>
</html>
        '''

# Global web dashboard instance
_web_dashboard = None

def get_web_dashboard() -> WebDashboard:
    """Get the global web dashboard instance."""
    global _web_dashboard
    if _web_dashboard is None:
        _web_dashboard = WebDashboard()
    return _web_dashboard
