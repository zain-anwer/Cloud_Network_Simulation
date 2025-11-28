import matplotlib.pyplot as plt
import pandas as pd
import os


def plot_throughput(csv_path: str = "outputs/logs/throughput.csv",
                   output_path: str = "outputs/plots/throughput_plot.png"):
    """Plot throughput over time from CSV data"""
    if not os.path.exists(csv_path):
        print(f"Warning: {csv_path} not found")
        return
        
    df = pd.read_csv(csv_path)
    
    if df.empty:
        print("No throughput data to plot")
        return
        
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    fig, axes = plt.subplots(2, 1, figsize=(10, 8))
    
    # Plot 1: Throughput over time
    axes[0].plot(df['time'], df['throughput_mbps'], marker='o', linestyle='-', markersize=4)
    axes[0].set_xlabel('Time (s)')
    axes[0].set_ylabel('Throughput (Mbps)')
    axes[0].set_title('Network Throughput Over Time')
    axes[0].grid(True, alpha=0.3)
    
    # Plot 2: Packet count over time
    axes[1].bar(df['time'], df['packet_count'], width=0.8, alpha=0.7)
    axes[1].set_xlabel('Time (s)')
    axes[1].set_ylabel('Packet Count')
    axes[1].set_title('Packets Delivered Per Time Window')
    axes[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Throughput plot saved to {output_path}")
    plt.close()


if __name__ == "__main__":
    plot_throughput()

