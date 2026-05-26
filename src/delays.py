import random

RANDOM_SEED = 42
MIN_DELAY_MINUTES = 2
MAX_DELAY_MINUTES = 30


def initialize_delays(seed: int = RANDOM_SEED) -> None:
    random.seed(seed)


def generate_delivery_delay() -> int:
    return random.randint(MIN_DELAY_MINUTES, MAX_DELAY_MINUTES)


def apply_delays_to_simulation(simulation_results: dict) -> dict:
    initialize_delays()

    print("⏱️  Applying random delivery delays...\n")

    total_delay = 0
    late_deliveries = 0

    for agent_id, data in simulation_results.items():
        for delivery in data["deliveries"]:
            delay = generate_delivery_delay()
            delivery["delay_minutes"] = delay
            delivery["status"] = "delivered_late" if delay > 15 else "delivered_on_time"

            total_delay += delay
            if delay > 15:
                late_deliveries += 1

            status_icon = "🔴" if delay > 15 else "🟢"
            print(f"   {status_icon} {delivery['package_id']} → {delay} min delay → {delivery['status']}")

    print(f"\n   📊 Delay Summary: {late_deliveries} late deliveries, {total_delay} total minutes delayed\n")

    return simulation_results
