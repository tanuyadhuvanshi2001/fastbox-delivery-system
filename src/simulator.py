from src.distance import euclidean_distance


def simulate_deliveries(assignments: dict, warehouses: dict, agents: dict) -> dict:
    print("🚚 Simulating deliveries...\n")

    results = {}

    for agent_id, packages in assignments.items():
        current_position = list(agents[agent_id])
        agent_total_distance = 0.0
        packages_delivered = []
        delivery_log = []

        print(f"    Agent {agent_id} starting at {current_position}")

        if not packages:
            print(f"     → No packages assigned. Agent stays put.\n")

        for package in packages:
            package_id       = package["id"]
            warehouse_id     = package["warehouse"]
            warehouse_coords = warehouses[warehouse_id]
            destination      = package["destination"]

            leg1 = euclidean_distance(current_position, warehouse_coords)
            leg2 = euclidean_distance(warehouse_coords, destination)
            trip_distance = round(leg1 + leg2, 2)

            agent_total_distance += trip_distance

            delivery_log.append({
                "package_id"    : package_id,
                "from_position" : list(current_position),
                "warehouse"     : warehouse_id,
                "destination"   : destination,
                "leg1_distance" : leg1,
                "leg2_distance" : leg2,
                "trip_distance" : trip_distance
            })

            packages_delivered.append(package_id)

            print(f"     📦 Delivering {package_id}:")
            print(f"        {current_position} → {warehouse_id}{warehouse_coords} (leg1: {leg1}) → {destination} (leg2: {leg2})")
            print(f"        Trip distance: {trip_distance}")

            current_position = list(destination)

        agent_total_distance = round(agent_total_distance, 2)
        print(f"     ✅ Total distance for {agent_id}: {agent_total_distance}\n")

        results[agent_id] = {
            "packages_delivered" : packages_delivered,
            "total_distance"     : agent_total_distance,
            "deliveries"         : delivery_log
        }

    return results
