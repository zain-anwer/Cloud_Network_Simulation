import csv
import json
import os
from typing import List, Dict
from simulator.packet import Packet
from datetime import datetime


class Logger:
    """Logger for exporting simulation data to CSV and JSON"""
    
    def __init__(self, output_dir: str = "outputs/logs"):
        self.output_dir = output_dir
        self.latency_data = []
        self.throughput_data = []
        self.packet_flow_data = []
        os.makedirs(output_dir, exist_ok=True)
        
    def log_packet(self, packet: Packet, current_time: float):
        """Log packet information"""
        latency = packet.get_latency()
        
        # Log latency
        if 'created' in packet.timestamps and 'delivered' in packet.timestamps:
            self.latency_data.append({
                'packet_id': packet.id,
                'src': packet.src,
                'dst': packet.dst,
                'size': packet.size,
                'latency_ms': latency * 1000,  # Convert to milliseconds
                'created_time': packet.timestamps.get('created', 0),
                'delivered_time': packet.timestamps.get('delivered', 0),
                'path': ' -> '.join(packet.path)
            })
            
        # Log packet flow
        self.packet_flow_data.append({
            'packet_id': packet.id,
            'src': packet.src,
            'dst': packet.dst,
            'size': packet.size,
            'path': packet.path,
            'timestamps': packet.timestamps,
            'current_time': current_time
        })
        
    def calculate_throughput(self, time_window: float = 1.0, start_time: float = 0.0):
        """Calculate throughput over time windows"""
        if not self.latency_data:
            return
            
        # Group packets by time windows
        window_start = start_time
        delivered_packets = [p for p in self.latency_data if 'delivered_time' in p]
        
        if not delivered_packets:
            return
            
        max_time = max(p['delivered_time'] for p in delivered_packets)
        
        if not isinstance(max_time, (int, float)):
            max_time = start_time + 10.0  # Default fallback
            
        while window_start < max_time:
            window_end = window_start + time_window
            
            # Count packets delivered in this window
            packets_in_window = [
                p for p in self.latency_data
                if isinstance(p, dict) and 'delivered_time' in p and 
                window_start <= p['delivered_time'] < window_end
            ]
            
            if packets_in_window:
                total_bytes = sum(p['size'] for p in packets_in_window)
                throughput_mbps = (total_bytes * 8) / (time_window * 1e6)  # Mbps
                
                self.throughput_data.append({
                    'time': window_start,
                    'throughput_mbps': throughput_mbps,
                    'packet_count': len(packets_in_window),
                    'total_bytes': total_bytes
                })
                
            window_start = window_end
            
    def export_latency_csv(self, filename: str = "latency.csv"):
        """Export latency data to CSV"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', newline='') as f:
            if not self.latency_data:
                return
                
            fieldnames = ['packet_id', 'src', 'dst', 'size', 'latency_ms', 
                         'created_time', 'delivered_time', 'path']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.latency_data)
            
    def export_throughput_csv(self, filename: str = "throughput.csv"):
        """Export throughput data to CSV"""
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', newline='') as f:
            if not self.throughput_data:
                return
                
            fieldnames = ['time', 'throughput_mbps', 'packet_count', 'total_bytes']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.throughput_data)
            
    def export_packet_flow_json(self, filename: str = "packet_flow.json"):
        """Export packet flow data to JSON"""
        filepath = os.path.join(self.output_dir, filename)
        
        # Convert timestamps to serializable format
        serializable_data = []
        for packet in self.packet_flow_data:
            serializable_packet = {
                'packet_id': packet['packet_id'],
                'src': packet['src'],
                'dst': packet['dst'],
                'size': packet['size'],
                'path': packet['path'],
                'timestamps': {k: float(v) for k, v in packet['timestamps'].items()},
                'current_time': float(packet['current_time'])
            }
            serializable_data.append(serializable_packet)
            
        with open(filepath, 'w') as f:
            json.dump(serializable_data, f, indent=2)
            
    def export_all(self, prefix: str = ""):
        """Export all data files"""
        if prefix:
            latency_file = f"{prefix}_latency.csv"
            throughput_file = f"{prefix}_throughput.csv"
            flow_file = f"{prefix}_packet_flow.json"
        else:
            latency_file = "latency.csv"
            throughput_file = "throughput.csv"
            flow_file = "packet_flow.json"
            
        self.export_latency_csv(latency_file)
        self.export_throughput_csv(throughput_file)
        self.export_packet_flow_json(flow_file)
        
    def reset(self):
        """Reset all logged data"""
        self.latency_data = []
        self.throughput_data = []
        self.packet_flow_data = []

