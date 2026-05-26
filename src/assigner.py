from src.distance import find_nearest_agent


def assign_packages(packages: list, warehouses: dict, agents: dict) -> dict:
    assignments = {agent_id: [] for agent_id in agents}

    print("📦 Assigning packages to nearest agents...")

    for package in packages:
        warehouse_id = package["warehouse"]
        warehouse_coords = warehouses[warehouse_id]
        nearest = find_nearest_agent(warehouse_coords, agents)
        assignments[nearest].append(package)
        print(f"   Package {package['id']} (at {warehouse_id} {warehouse_coords}) → assigned to Agent {nearest}")

    print()
    return assignments


def display_assignments(assignments: dict) -> None:
    print("=" * 50)
    print("📋 ASSIGNMENT SUMMARY")
    print("=" * 50)

    for agent_id, packages in assignments.items():
        if packages:
            package_ids = [p["id"] for p in packages]
            print(f"  Agent {agent_id}: {len(packages)} package(s) → {package_ids}")
        else:
            print(f"  Agent {agent_id}: No packages assigned")

    print("=" * 50)
    print()
