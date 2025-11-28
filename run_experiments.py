#!/usr/bin/env python3
"""
Main script to run all experiments
"""
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from experiments.run_linear import run_linear_experiment
    from experiments.run_tree import run_tree_experiment
    from experiments.run_mesh import run_mesh_experiment
except ImportError as e:
    print("Error importing modules:", e)
    print("\nPlease make sure all dependencies are installed:")
    print("  pip install -r requirements.txt")
    print("\nOr run the setup script:")
    print("  ./setup.sh")
    sys.exit(1)


def main():
    """Run all experiments"""
    if len(sys.argv) > 1:
        experiment = sys.argv[1].lower()
        if experiment == "linear":
            run_linear_experiment()
        elif experiment == "tree":
            run_tree_experiment()
        elif experiment == "mesh":
            run_mesh_experiment()
        else:
            print(f"Unknown experiment: {experiment}")
            print("Usage: python3 run_experiments.py [linear|tree|mesh|all]")
            sys.exit(1)
    else:
        # Run all experiments
        print("Running all experiments...\n")
        run_linear_experiment()
        print("\n")
        run_tree_experiment()
        print("\n")
        run_mesh_experiment()


if __name__ == "__main__":
    main()

