# Cloud Network Simulation and Visualization

A comprehensive event-driven network simulator for analyzing packet flows, routing behavior, latency, throughput, and congestion in cloud networks.

## Quick Start

**If you have a virtual environment (.venv):**
```bash
source .venv/bin/activate  # Activate virtual environment
python3 run_experiments.py linear  # Run an experiment
```

**If dependencies aren't installed:**
```bash
./setup.sh  # Run setup script (installs everything)
source .venv/bin/activate
python3 run_experiments.py
```

**Test your setup:**
```bash
python3 test_setup.py  # Verify all dependencies
```

## Features

- **Modular Network Model**: Nodes (routers and hosts) with configurable links (bandwidth, delay, queueing)
- **Event-Driven Simulation Engine**: Discrete event simulation for accurate packet transmission modeling
- **Static Routing**: Shortest-path routing using NetworkX
- **Congestion Control**: Simple queue-based congestion detection and management
- **Measurement & Logging**: CSV/JSON export of latency and throughput metrics
- **Visualization**: Automated plots for packet flow, latency distribution, and throughput over time
- **Multiple Topologies**: Pre-configured linear, tree, and mesh topologies

## Project Structure

```
.
├── simulator/           # Core simulation components
│   ├── topology.py     # Topology loading and management
│   ├── node.py         # Node classes (Host, Router)
│   ├── link.py         # Link class with queueing
│   ├── packet.py       # Packet class with timestamp tracking
│   ├── routing.py      # Routing table generation
│   ├── event_engine.py # Event-driven simulation engine
│   ├── congestion.py   # Congestion control mechanisms
│   └── logger.py       # Data logging and export
├── visualizations/      # Plotting and visualization
│   ├── graph.py        # Network graph generation
│   ├── plot_latency.py # Latency visualization
│   ├── plot_throughput.py # Throughput visualization
│   └── plot_flow.py    # Packet flow visualization
├── experiments/        # Experiment runners
│   ├── run_linear.py   # Linear topology experiment
│   ├── run_tree.py     # Tree topology experiment
│   └── run_mesh.py     # Mesh topology experiment
├── configs/           # Topology configurations (YAML)
│   ├── linear_topology.yaml
│   ├── tree_topology.yaml
│   └── mesh_topology.yaml
├── outputs/           # Generated outputs
│   ├── logs/          # CSV/JSON data files
│   └── plots/         # Visualization images
└── main.py            # Basic topology and routing demo

```

## Installation

### Quick Setup (Recommended)

### Manual Setup

1. **Create and activate virtual environment** (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

### Using the Project

**Activate virtual environment** (if using one):
```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

**Run experiments:**
```bash
python3 run_experiments.py linear    # Run linear topology
python3 run_experiments.py tree      # Run tree topology
python3 run_experiments.py mesh      # Run mesh topology
python3 run_experiments.py           # Run all experiments
```

Required packages:
- `networkx` - Graph operations and routing
- `pyyaml` - Configuration file parsing
- `matplotlib` - Plotting and visualization
- `pandas` - Data analysis
- `numpy` - Numerical operations

## Usage

### Quick Start

Run a single experiment:
```bash
python3 run_experiments.py linear
python3 run_experiments.py tree
python3 run_experiments.py mesh
```

Run all experiments:
```bash
python3 run_experiments.py
```

### Basic Example

```python
from simulator.topology import Topology
from simulator.event_engine import EventEngine
from simulator.logger import Logger

# Load topology
topology = Topology("configs/linear_topology.yaml")

# Initialize simulation
engine = EventEngine(topology)
logger = Logger("outputs/logs")

# Inject packets
engine.inject_packet("PC1", "Server1", size=1024, packet_id=0, time=0.0)
engine.inject_packet("PC2", "Server1", size=2048, packet_id=1, time=0.1)

# Run simulation
engine.run(max_time=10.0)

# Log and export data
for packet in engine.get_packets():
    logger.log_packet(packet, engine.get_current_time())
    
logger.calculate_throughput()
logger.export_all()
```

## Configuration

Topologies are defined in YAML format. Example (`configs/linear_topology.yaml`):

```yaml
nodes:
  - name: PC1
    type: host
    ip: 10.0.0.1
  - name: Router1
    type: router
    ip: 10.0.0.254

links:
  - endpoints: [PC1, Router1]
    bandwidth: 100    # Mbps
    delay: 10          # milliseconds
```

## Outputs

After running experiments, outputs are generated in:

- **`outputs/logs/`**: 
  - `*_latency.csv` - Per-packet latency measurements
  - `*_throughput.csv` - Throughput over time windows
  - `*_packet_flow.json` - Complete packet flow traces

- **`outputs/plots/`**:
  - `*_latency_plot.png` - Latency distribution and timeline
  - `*_throughput_plot.png` - Throughput and packet count over time
  - `*_packet_flow.png` - Network topology with packet paths

## Key Components

### Event Engine
Discrete event simulation engine that processes:
- Packet creation
- Packet transmission
- Packet arrival
- Packet delivery

### Congestion Controller
Monitors link queues and implements:
- Queue size limits
- Congestion detection
- Packet dropping (when configured)
- Queue delay calculation

### Logger
Exports simulation data in multiple formats:
- CSV for analysis in spreadsheet tools
- JSON for programmatic access
- Automatic throughput calculation

## Methodology

1. **Topology Loading**: YAML configuration parsed into node and link objects
2. **Routing**: Shortest-path routing tables generated using NetworkX
3. **Packet Injection**: Packets created with source, destination, and size
4. **Event Processing**: Events scheduled and processed in chronological order
5. **Measurement**: Timestamps tracked for latency calculation
6. **Visualization**: Automated plotting of results

## Results Analysis

The simulator provides:
- **Latency Metrics**: Per-packet latency, average latency, distribution
- **Throughput Metrics**: Mbps over time windows, packet delivery rates
- **Path Analysis**: Complete packet paths through the network
- **Congestion Stats**: Queue utilization and bottleneck identification

## Limitations

- Simplified queueing model (no complex scheduling)
- Static routing only (no dynamic routing protocols)
- Basic congestion control (queue-based, no TCP-like algorithms)
- No packet loss modeling beyond queue overflow

## Future Enhancements

- Dynamic routing protocols (OSPF, BGP)
- Advanced congestion control (TCP-like algorithms)
- Packet loss and retransmission
- Multiple traffic patterns and workloads
- Real-time visualization

## License

Educational project for cloud network simulation and analysis.

## Author

Cloud Network Simulation Project

