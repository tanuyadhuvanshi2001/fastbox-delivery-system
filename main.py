import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.loader      import load_data
from src.assigner    import assign_packages, display_assignments
from src.simulator   import simulate_deliveries
from src.reporter    import generate_report, save_report, print_report
from src.delays      import apply_delays_to_simulation
from src.ascii_map   import print_ascii_map
from src.new_agent   import simulate_new_agent_scenario
from src.csv_export  import export_top_performer_to_csv


def resolve_paths() -> tuple:
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = "data/input.json"

    base_name   = os.path.splitext(os.path.basename(input_file))[0]
    output_file = f"output/report_{base_name}.json"
    csv_file    = f"output/top_performer_{base_name}.csv"

    return input_file, output_file, csv_file


def run_simulation(input_file: str, output_file: str, csv_file: str):
    print("\n" + "🚀 " * 18)
    print("   FASTBOX MYSTERY DELIVERY SYSTEM — Starting Simulation")
    print("🚀 " * 18)
    print(f"\n   📂 Input  : {input_file}")
    print(f"   📝 Output : {output_file}\n")

    try:
        data = load_data(input_file)
    except (FileNotFoundError, ValueError) as e:
        print(f"❌ Data loading failed: {e}")
        sys.exit(1)

    warehouses = data["warehouses"]
    agents     = data["agents"]
    packages   = data["packages"]

    print_ascii_map(warehouses, agents, packages)

    assignments = assign_packages(packages, warehouses, agents)
    display_assignments(assignments)

    simulation_results = simulate_deliveries(assignments, warehouses, agents)

    simulation_results = apply_delays_to_simulation(simulation_results)

    report = generate_report(simulation_results)
    print_report(report)
    save_report(report, output_file)

    export_top_performer_to_csv(report, simulation_results, csv_file)

    print("=" * 55)
    print("   🆕 BONUS: New Agent Mid-Day Scenario")
    print("=" * 55)
    updated_agents, updated_assignments = simulate_new_agent_scenario(agents, packages, warehouses)
    display_assignments(updated_assignments)

    print("\n✅ All done! Check the output/ folder for report.json and top_performer.csv\n")


if __name__ == "__main__":
    input_file, output_file, csv_file = resolve_paths()
    run_simulation(input_file, output_file, csv_file)
