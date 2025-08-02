"""
Performance Analytics Module

Advanced performance monitoring and analytics for CodePulse Monitor.
"""

import time
import threading
import queue
from collections import defaultdict, deque
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
import json
import os

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

from utils.logger import get_logger

logger = get_logger(__name__)

class PerformanceMetrics:
    """Container for performance metrics."""
    
    def __init__(self):
        self.timestamp = datetime.now()
        self.cpu_usage = 0.0
        self.memory_usage = 0.0
        self.disk_io = {'read': 0, 'write': 0}
        self.network_io = {'sent': 0, 'recv': 0}
        self.file_changes = 0
        self.script_restarts = 0
        self.active_processes = 0
        self.response_time = 0.0
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert metrics to dictionary."""
        return {
            'timestamp': self.timestamp.isoformat(),
            'cpu_usage': self.cpu_usage,
            'memory_usage': self.memory_usage,
            'disk_io': self.disk_io,
            'network_io': self.network_io,
            'file_changes': self.file_changes,
            'script_restarts': self.script_restarts,
            'active_processes': self.active_processes,
            'response_time': self.response_time
        }

class PerformanceAnalytics:
    """Advanced performance analytics system."""
    
    def __init__(self, max_history: int = 1000):
        """Initialize performance analytics."""
        self.max_history = max_history
        self.metrics_history = deque(maxlen=max_history)
        self.session_stats = defaultdict(int)
        self.alerts = []
        self.alert_thresholds = {
            'cpu_usage': 80.0,
            'memory_usage': 85.0,
            'response_time': 5.0,
            'error_rate': 10.0
        }
        
        self._monitoring = False
        self._monitor_thread = None
        self._metrics_queue = queue.Queue()
        
        # Performance counters
        self.counters = {
            'file_changes': 0,
            'script_restarts': 0,
            'errors': 0,
            'warnings': 0,
            'total_operations': 0
        }
        
        # Time tracking
        self.operation_times = defaultdict(list)
        self.start_time = datetime.now()
        
        # Historical data for trends
        self.hourly_stats = defaultdict(lambda: defaultdict(list))
        self.daily_stats = defaultdict(lambda: defaultdict(list))
        
    def start_monitoring(self):
        """Start performance monitoring."""
        if not self._monitoring:
            self._monitoring = True
            self._monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
            self._monitor_thread.start()
            logger.info("Performance monitoring started")
    
    def stop_monitoring(self):
        """Stop performance monitoring."""
        self._monitoring = False
        if self._monitor_thread:
            self._monitor_thread.join(timeout=1.0)
        logger.info("Performance monitoring stopped")
    
    def _monitor_loop(self):
        """Main monitoring loop."""
        last_disk_io = None
        last_network_io = None
        
        while self._monitoring:
            try:
                metrics = PerformanceMetrics()
                
                if PSUTIL_AVAILABLE:
                    # System metrics
                    metrics.cpu_usage = psutil.cpu_percent(interval=0.1)
                    metrics.memory_usage = psutil.virtual_memory().percent
                    
                    # Disk I/O
                    disk_io = psutil.disk_io_counters()
                    if disk_io and last_disk_io:
                        metrics.disk_io = {
                            'read': disk_io.read_bytes - last_disk_io.read_bytes,
                            'write': disk_io.write_bytes - last_disk_io.write_bytes
                        }
                    last_disk_io = disk_io
                    
                    # Network I/O
                    network_io = psutil.net_io_counters()
                    if network_io and last_network_io:
                        metrics.network_io = {
                            'sent': network_io.bytes_sent - last_network_io.bytes_sent,
                            'recv': network_io.bytes_recv - last_network_io.bytes_recv
                        }
                    last_network_io = network_io
                
                # Application metrics
                metrics.file_changes = self.counters.get('file_changes', 0)
                metrics.script_restarts = self.counters.get('script_restarts', 0)
                metrics.active_processes = len(self._get_active_processes())
                
                # Calculate average response time
                if self.operation_times:
                    recent_times = []
                    cutoff = datetime.now() - timedelta(minutes=1)
                    for operation, times in self.operation_times.items():
                        recent_times.extend([t for t in times if t['timestamp'] > cutoff])
                    
                    if recent_times:
                        metrics.response_time = sum(t['duration'] for t in recent_times) / len(recent_times)
                
                # Store metrics
                self.metrics_history.append(metrics)
                self._update_historical_stats(metrics)
                self._check_alerts(metrics)
                
                # Process queued metrics updates
                try:
                    while True:
                        update = self._metrics_queue.get_nowait()
                        self._process_metrics_update(update)
                except queue.Empty:
                    pass
                
                time.sleep(1.0)  # Update every second
                
            except Exception as e:
                logger.error(f"Error in performance monitoring: {e}")
                time.sleep(5.0)  # Wait longer on error
    
    def _get_active_processes(self) -> List[Dict[str, Any]]:
        """Get list of active processes managed by the application."""
        # This would be implemented to interface with the process manager
        # For now, return empty list
        return []
    
    def _update_historical_stats(self, metrics: PerformanceMetrics):
        """Update historical statistics."""
        now = metrics.timestamp
        hour_key = now.strftime('%Y-%m-%d-%H')
        day_key = now.strftime('%Y-%m-%d')
        
        # Hourly stats
        self.hourly_stats[hour_key]['cpu_usage'].append(metrics.cpu_usage)
        self.hourly_stats[hour_key]['memory_usage'].append(metrics.memory_usage)
        self.hourly_stats[hour_key]['file_changes'].append(metrics.file_changes)
        
        # Daily stats
        self.daily_stats[day_key]['cpu_usage'].append(metrics.cpu_usage)
        self.daily_stats[day_key]['memory_usage'].append(metrics.memory_usage)
        self.daily_stats[day_key]['file_changes'].append(metrics.file_changes)
    
    def _check_alerts(self, metrics: PerformanceMetrics):
        """Check for performance alerts."""
        alerts = []
        
        if metrics.cpu_usage > self.alert_thresholds['cpu_usage']:
            alerts.append({
                'type': 'cpu_high',
                'message': f"High CPU usage: {metrics.cpu_usage:.1f}%",
                'timestamp': metrics.timestamp,
                'severity': 'warning'
            })
        
        if metrics.memory_usage > self.alert_thresholds['memory_usage']:
            alerts.append({
                'type': 'memory_high',
                'message': f"High memory usage: {metrics.memory_usage:.1f}%",
                'timestamp': metrics.timestamp,
                'severity': 'warning'
            })
        
        if metrics.response_time > self.alert_thresholds['response_time']:
            alerts.append({
                'type': 'response_slow',
                'message': f"Slow response time: {metrics.response_time:.2f}s",
                'timestamp': metrics.timestamp,
                'severity': 'warning'
            })
        
        for alert in alerts:
            self.alerts.append(alert)
            logger.warning(f"Performance alert: {alert['message']}")
        
        # Keep only recent alerts
        cutoff = datetime.now() - timedelta(hours=24)
        self.alerts = [a for a in self.alerts if a['timestamp'] > cutoff]
    
    def _process_metrics_update(self, update: Dict[str, Any]):
        """Process a metrics update from the queue."""
        update_type = update.get('type')
        
        if update_type == 'counter_increment':
            counter = update.get('counter')
            increment = update.get('increment', 1)
            self.counters[counter] = self.counters.get(counter, 0) + increment
        
        elif update_type == 'operation_time':
            operation = update.get('operation')
            duration = update.get('duration')
            timestamp = update.get('timestamp', datetime.now())
            
            self.operation_times[operation].append({
                'duration': duration,
                'timestamp': timestamp
            })
            
            # Keep only recent operation times
            cutoff = datetime.now() - timedelta(minutes=10)
            self.operation_times[operation] = [
                t for t in self.operation_times[operation] if t['timestamp'] > cutoff
            ]
    
    def record_file_change(self):
        """Record a file change event."""
        self._metrics_queue.put({
            'type': 'counter_increment',
            'counter': 'file_changes'
        })
    
    def record_script_restart(self):
        """Record a script restart event."""
        self._metrics_queue.put({
            'type': 'counter_increment',
            'counter': 'script_restarts'
        })
    
    def record_error(self):
        """Record an error event."""
        self._metrics_queue.put({
            'type': 'counter_increment',
            'counter': 'errors'
        })
    
    def record_operation_time(self, operation: str, duration: float):
        """Record the time taken for an operation."""
        self._metrics_queue.put({
            'type': 'operation_time',
            'operation': operation,
            'duration': duration,
            'timestamp': datetime.now()
        })
    
    def get_current_metrics(self) -> Optional[PerformanceMetrics]:
        """Get the most recent metrics."""
        return self.metrics_history[-1] if self.metrics_history else None
    
    def get_metrics_history(self, minutes: int = 60) -> List[PerformanceMetrics]:
        """Get metrics history for the specified time period."""
        cutoff = datetime.now() - timedelta(minutes=minutes)
        return [m for m in self.metrics_history if m.timestamp > cutoff]
    
    def get_session_summary(self) -> Dict[str, Any]:
        """Get summary statistics for the current session."""
        if not self.metrics_history:
            return {}
        
        recent_metrics = self.get_metrics_history(60)  # Last hour
        
        summary = {
            'session_duration': (datetime.now() - self.start_time).total_seconds(),
            'total_file_changes': self.counters.get('file_changes', 0),
            'total_script_restarts': self.counters.get('script_restarts', 0),
            'total_errors': self.counters.get('errors', 0),
            'total_operations': self.counters.get('total_operations', 0),
            'alerts_count': len(self.alerts)
        }
        
        if recent_metrics:
            cpu_values = [m.cpu_usage for m in recent_metrics if m.cpu_usage > 0]
            memory_values = [m.memory_usage for m in recent_metrics if m.memory_usage > 0]
            
            if cpu_values:
                summary.update({
                    'avg_cpu_usage': sum(cpu_values) / len(cpu_values),
                    'max_cpu_usage': max(cpu_values),
                    'min_cpu_usage': min(cpu_values)
                })
            
            if memory_values:
                summary.update({
                    'avg_memory_usage': sum(memory_values) / len(memory_values),
                    'max_memory_usage': max(memory_values),
                    'min_memory_usage': min(memory_values)
                })
        
        return summary
    
    def get_performance_trends(self) -> Dict[str, Any]:
        """Get performance trends analysis."""
        if len(self.metrics_history) < 10:
            return {'status': 'insufficient_data'}
        
        recent = list(self.metrics_history)[-50:]  # Last 50 data points
        older = list(self.metrics_history)[-100:-50] if len(self.metrics_history) >= 100 else []
        
        trends = {}
        
        if older:
            # Calculate trends
            recent_cpu = [m.cpu_usage for m in recent if m.cpu_usage > 0]
            older_cpu = [m.cpu_usage for m in older if m.cpu_usage > 0]
            
            if recent_cpu and older_cpu:
                recent_avg = sum(recent_cpu) / len(recent_cpu)
                older_avg = sum(older_cpu) / len(older_cpu)
                trends['cpu_trend'] = 'increasing' if recent_avg > older_avg else 'decreasing'
                trends['cpu_change'] = ((recent_avg - older_avg) / older_avg) * 100
            
            recent_memory = [m.memory_usage for m in recent if m.memory_usage > 0]
            older_memory = [m.memory_usage for m in older if m.memory_usage > 0]
            
            if recent_memory and older_memory:
                recent_avg = sum(recent_memory) / len(recent_memory)
                older_avg = sum(older_memory) / len(older_memory)
                trends['memory_trend'] = 'increasing' if recent_avg > older_avg else 'decreasing'
                trends['memory_change'] = ((recent_avg - older_avg) / older_avg) * 100
        
        return trends
    
    def export_metrics(self, filepath: str):
        """Export metrics to JSON file."""
        try:
            data = {
                'export_timestamp': datetime.now().isoformat(),
                'session_summary': self.get_session_summary(),
                'metrics_history': [m.to_dict() for m in self.metrics_history],
                'alerts': self.alerts,
                'counters': dict(self.counters),
                'performance_trends': self.get_performance_trends()
            }
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2, default=str)
            
            logger.info(f"Metrics exported to: {filepath}")
            
        except Exception as e:
            logger.error(f"Failed to export metrics: {e}")
            raise

# Global performance analytics instance
_performance_analytics = None

def get_performance_analytics() -> PerformanceAnalytics:
    """Get the global performance analytics instance."""
    global _performance_analytics
    if _performance_analytics is None:
        _performance_analytics = PerformanceAnalytics()
    return _performance_analytics

# Decorator for timing operations
def time_operation(operation_name: str):
    """Decorator to time operations and record metrics."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                return result
            finally:
                duration = time.time() - start_time
                get_performance_analytics().record_operation_time(operation_name, duration)
        return wrapper
    return decorator
