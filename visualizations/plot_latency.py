import matplotlib.pyplot as plt
import pandas as pd
import os


def plot_latency(csv_path: str = "outputs/logs/latency.csv", 
                 output_path: str = "outputs/plots/latency_plot.png"):
    """Plot latency distribution from CSV data"""
    if not os.path.exists(csv_path):
        print(f"Warning: {csv_path} not found")
        return
        
    df = pd.read_csv(csv_path)
    
    if df.empty:
        print("No latency data to plot")
        return
        
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    fig, axes = plt.subplots(2, 1, figsize=(10, 8))
    
    # Plot 1: Latency over time
    axes[0].scatter(df['delivered_time'], df['latency_ms'], alpha=0.6)
    axes[0].set_xlabel('Delivery Time (s)')
    axes[0].set_ylabel('Latency (ms)')
    axes[0].set_title('Packet Latency Over Time')
    axes[0].grid(True, alpha=0.3)
    
    # Plot 2: Latency histogram
    axes[1].hist(df['latency_ms'], bins=20, edgecolor='black', alpha=0.7)
    axes[1].set_xlabel('Latency (ms)')
    axes[1].set_ylabel('Frequency')
    axes[1].set_title('Latency Distribution')
    axes[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Latency plot saved to {output_path}")
    plt.close()


if __name__ == "__main__":
    plot_latency()

