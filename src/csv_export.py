import csv
import os


def export_top_performer_to_csv(report, simulation_results, output_path="output/top_performer.csv"):
    best_agent = report.get("best_agent")
    if not best_agent:
        print("⚠️  No best agent found. CSV export skipped.")
        return

    deliveries = simulation_results.get(best_agent, {}).get("deliveries", [])
    if not deliveries:
        print(f"⚠️  No deliveries found for {best_agent}. CSV export skipped.")
        return

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    fieldnames = [
        "package_id", "from_x", "from_y", "warehouse",
        "dest_x", "dest_y", "leg1_distance", "leg2_distance",
        "trip_distance", "delay_minutes", "status"
    ]

    with open(output_path, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for delivery in deliveries:
            from_pos    = delivery.get("from_position", [0, 0])
            destination = delivery.get("destination", [0, 0])
            writer.writerow({
                "package_id"    : delivery["package_id"],
                "from_x"        : from_pos[0],
                "from_y"        : from_pos[1],
                "warehouse"     : delivery["warehouse"],
                "dest_x"        : destination[0],
                "dest_y"        : destination[1],
                "leg1_distance" : delivery["leg1_distance"],
                "leg2_distance" : delivery["leg2_distance"],
                "trip_distance" : delivery["trip_distance"],
                "delay_minutes" : delivery.get("delay_minutes", 0),
                "status"        : delivery.get("status", "delivered_on_time")
            })

    agent_report = report[best_agent]
    print(f"\n📄 CSV Export — Top Performer: {best_agent}")
    print(f"   Packages  : {agent_report['packages_delivered']}")
    print(f"   Distance  : {agent_report['total_distance']} units")
    print(f"   Efficiency: {agent_report['efficiency']} units/package")
    print(f"   Saved to  : '{output_path}'\n")
