import json
import math
from typing import Dict, Tuple

def euclidean(p1: Tuple[int, int], p2: Tuple[int, int]) -> float:
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

def normalize_input(data: dict) -> tuple[dict, dict, list]:
 
    if isinstance(data["warehouses"], list):
        warehouses = {
            w["id"]: tuple(w["location"]) for w in data["warehouses"]
        }
    else:
        warehouses = {
            k: tuple(v) for k, v in data["warehouses"].items()
        }

    if isinstance(data["agents"], list):
        agents = {
            a["id"]: tuple(a["location"]) for a in data["agents"]
        }
    else:
        agents = {
            k: tuple(v) for k, v in data["agents"].items()
        }
        
    packages = []
    for p in data["packages"]:
        packages.append({
            "id": p["id"],
            "warehouse": p.get("warehouse") or p.get("warehouse_id"),
            "destination": tuple(p["destination"])
        })

    return warehouses, agents, packages

def main():
    with open("base_case.json", "r") as f:
        data = json.load(f)

    warehouses, agents, packages = normalize_input(data)

    stats = {
        aid: {"packages_delivered": 0, "total_distance": 0.0}
        for aid in agents
    }

    for pkg in packages:
        w_loc = warehouses[pkg["warehouse"]]

        nearest_agent = None
        min_dist = float("inf")

        for aid, a_loc in agents.items():
            d = euclidean(a_loc, w_loc)
            if d < min_dist or (
                math.isclose(d, min_dist) and aid < nearest_agent
            ):
                min_dist = d
                nearest_agent = aid

        delivery_dist = (
            euclidean(agents[nearest_agent], w_loc) +
            euclidean(w_loc, pkg["destination"])
        )

        stats[nearest_agent]["packages_delivered"] += 1
        stats[nearest_agent]["total_distance"] += delivery_dist

    report = {}
    best_agent = None
    best_efficiency = float("inf")

    for aid, s in stats.items():
        pkgs = s["packages_delivered"]
        total = round(s["total_distance"], 2)

        efficiency = round(total / pkgs, 2) if pkgs > 0 else float("inf")

        report[aid] = {
            "packages_delivered": pkgs,
            "total_distance": total,
            "efficiency": efficiency
        }

        if efficiency < best_efficiency:
            best_efficiency = efficiency
            best_agent = aid

    report["best_agent"] = best_agent

    with open("report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("report.json generated")

if __name__ == "__main__":
    main()
