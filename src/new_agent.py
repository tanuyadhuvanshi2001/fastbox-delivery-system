from src.distance import find_nearest_agent


def add_new_agent(new_agent_id, new_agent_position, agents, packages, warehouses, existing_assignments):
    print(f"\n🆕 New agent '{new_agent_id}' joining at position {new_agent_position}!")

    updated_agents = dict(agents)
    updated_agents[new_agent_id] = new_agent_position

    assigned_package_ids = set()
    for pkg_list in existing_assignments.values():
        for pkg in pkg_list:
            assigned_package_ids.add(pkg["id"])

    unassigned_packages = [pkg for pkg in packages if pkg["id"] not in assigned_package_ids]

    if not unassigned_packages:
        print(f"   ℹ️  No unassigned packages left. Agent {new_agent_id} is on standby.\n")
        existing_assignments[new_agent_id] = []
        return existing_assignments

    print(f"   📦 {len(unassigned_packages)} unassigned package(s) found: {[p['id'] for p in unassigned_packages]}")
    print(f"   🔄 Re-assigning among all agents including {new_agent_id}...\n")

    existing_assignments[new_agent_id] = []

    for package in unassigned_packages:
        warehouse_coords = warehouses[package["warehouse"]]
        nearest = find_nearest_agent(warehouse_coords, updated_agents)
        existing_assignments[nearest].append(package)
        print(f"   Package {package['id']} → reassigned to Agent {nearest}")

    print()
    return existing_assignments


def simulate_new_agent_scenario(agents, packages, warehouses):
    from src.assigner import assign_packages

    mid = len(packages) // 2
    first_batch  = packages[:mid]
    second_batch = packages[mid:]

    print(f"🌅 Morning shift: assigning first {len(first_batch)} package(s)...")
    assignments = assign_packages(first_batch, warehouses, agents)

    updated_agents = dict(agents)
    updated_agents["A_NEW"] = [50, 50]

    updated_assignments = add_new_agent(
        "A_NEW", [50, 50], agents, second_batch, warehouses, assignments
    )

    return updated_agents, updated_assignments
