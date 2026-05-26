GRID_WIDTH  = 60
GRID_HEIGHT = 25


def scale_coordinate(value: float, max_value: float, grid_size: int) -> int:
    if max_value == 0:
        return 0
    scaled = int((value / max_value) * (grid_size - 1))
    return max(0, min(scaled, grid_size - 1))


def build_ascii_map(warehouses: dict, agents: dict, packages: list) -> str:
    all_x = []
    all_y = []

    for coords in warehouses.values():
        all_x.append(coords[0])
        all_y.append(coords[1])

    for coords in agents.values():
        all_x.append(coords[0])
        all_y.append(coords[1])

    for pkg in packages:
        all_x.append(pkg["destination"][0])
        all_y.append(pkg["destination"][1])

    max_x = max(all_x) if all_x else 100
    max_y = max(all_y) if all_y else 100

    grid = [["." for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

    for pkg in packages:
        px = scale_coordinate(pkg["destination"][0], max_x, GRID_WIDTH)
        py = scale_coordinate(pkg["destination"][1], max_y, GRID_HEIGHT)
        grid[GRID_HEIGHT - 1 - py][px] = "*"

    for w_id, coords in warehouses.items():
        wx = scale_coordinate(coords[0], max_x, GRID_WIDTH)
        wy = scale_coordinate(coords[1], max_y, GRID_HEIGHT)
        grid[GRID_HEIGHT - 1 - wy][wx] = "W"

    for a_id, coords in agents.items():
        ax = scale_coordinate(coords[0], max_x, GRID_WIDTH)
        ay = scale_coordinate(coords[1], max_y, GRID_HEIGHT)
        grid[GRID_HEIGHT - 1 - ay][ax] = "A"

    border_top    = "┌" + "─" * GRID_WIDTH + "┐"
    border_bottom = "└" + "─" * GRID_WIDTH + "┘"

    lines = [border_top]
    for row in grid:
        lines.append("│" + "".join(row) + "│")
    lines.append(border_bottom)

    return "\n".join(lines)


def print_ascii_map(warehouses: dict, agents: dict, packages: list) -> None:
    print("\n" + "=" * 62)
    print("            🗺️  FASTBOX DELIVERY ROUTE MAP")
    print("=" * 62)
    print(build_ascii_map(warehouses, agents, packages))
    print("\n  Legend:")
    print("    W  = Warehouse    A  = Agent    *  = Destination    . = Empty")
    print("\n  Warehouses : " + ", ".join(f"{k}={v}" for k, v in warehouses.items()))
    print("  Agents     : " + ", ".join(f"{k}={v}" for k, v in agents.items()))
    print("=" * 62 + "\n")
