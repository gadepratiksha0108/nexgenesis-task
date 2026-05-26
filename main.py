import json
import math

def calculate_distance(point1, point2):
    return math.sqrt(
        (point2[0] - point1[0]) ** 2 +
        (point2[1] - point1[1]) ** 2
    )

with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]

report = {}

for agent_id in agents:
    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0
    }

for package in packages:

    warehouse_id = package["warehouse"]
    warehouse_location = warehouses[warehouse_id]

    nearest_agent = None
    minimum_distance = float("inf")

    for agent_id, agent_location in agents.items():

        dist = calculate_distance(
            agent_location,
            warehouse_location
        )

        if dist < minimum_distance:
            minimum_distance = dist
            nearest_agent = agent_id

    delivery_distance = calculate_distance(
        warehouse_location,
        package["destination"]
    )

    total_trip_distance = (
        minimum_distance +
        delivery_distance
    )

    report[nearest_agent]["packages_delivered"] += 1

    report[nearest_agent]["total_distance"] += (
        total_trip_distance
    )

for agent_id in report:

    delivered = report[agent_id]["packages_delivered"]
    total_distance = report[agent_id]["total_distance"]

    if delivered > 0:

        efficiency = total_distance / delivered

        report[agent_id]["efficiency"] = round(
            efficiency,
            2
        )

    else:
        report[agent_id]["efficiency"] = 0

    report[agent_id]["total_distance"] = round(
        total_distance,
        2
    )

best_agent = None
best_efficiency = float("inf")

for agent_id in report:

    efficiency = report[agent_id]["efficiency"]

    if efficiency < best_efficiency:
        best_efficiency = efficiency
        best_agent = agent_id

report["best_agent"] = best_agent

with open("report.json", "w") as file:
    json.dump(report, file, indent=4)

print("Simulation completed!")
print("Report generated in report.json")