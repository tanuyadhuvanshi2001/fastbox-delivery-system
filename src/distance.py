import math


def euclidean_distance(point_a: list, point_b: list) -> float:
    x1, y1 = point_a
    x2, y2 = point_b
    return round(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2), 2)


def find_nearest_agent(warehouse_coords: list, agents: dict) -> str:
    nearest_agent = None
    shortest_distance = float("inf")

    for agent_id, agent_coords in agents.items():
        dist = euclidean_distance(agent_coords, warehouse_coords)
        if dist < shortest_distance:
            shortest_distance = dist
            nearest_agent = agent_id

    return nearest_agent
