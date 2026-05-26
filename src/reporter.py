import json
import os


def generate_report(simulation_results: dict) -> dict:
    report = {}
    best_agent = None
    best_efficiency = float("inf")

    for agent_id, data in simulation_results.items():
        packages_count = len(data["packages_delivered"])
        total_distance = data["total_distance"]

        if packages_count > 0:
            efficiency = round(total_distance / packages_count, 2)
        else:
            efficiency = 0.0

        report[agent_id] = {
            "packages_delivered": packages_count,
            "total_distance"    : total_distance,
            "efficiency"        : efficiency
        }

        if packages_count > 0 and efficiency < best_efficiency:
            best_efficiency = efficiency
            best_agent = agent_id

    report["best_agent"] = best_agent
    return report


def save_report(report: dict, output_path: str) -> None:
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w") as f:
        json.dump(report, f, indent=4)

    print(f"💾 Report saved to '{output_path}'")


def print_report(report: dict) -> None:
    print("\n" + "=" * 55)
    print("          📊 FASTBOX DELIVERY — FINAL REPORT")
    print("=" * 55)

    for key, value in report.items():
        if key == "best_agent":
            continue
        print(f"  Agent {key}:")
        print(f"    Packages Delivered : {value['packages_delivered']}")
        print(f"    Total Distance     : {value['total_distance']} units")
        print(f"    Efficiency Score   : {value['efficiency']} units/package")
        print()

    print(f"  🏆 Best Agent (most efficient) : {report['best_agent']}")
    print("=" * 55)
    print()
