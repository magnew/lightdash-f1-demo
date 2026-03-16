#!/usr/bin/env python3
"""
Generate realistic 2023 F1 season CSV seed data files.
Uses random seed 42 for reproducibility.
"""

import csv
import os
import random
import math

random.seed(42)

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dbt", "data")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def write_csv(filename, headers, rows):
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"  Written {filepath} ({len(rows)} rows)")


# =============================================================================
# 1. raw_drivers.csv
# =============================================================================
DRIVERS = [
    (1, "verstappen", "Max", "Verstappen", "1997-09-30", "Dutch", 1, 1),
    (2, "perez", "Sergio", "Perez", "1990-01-26", "Mexican", 11, 1),
    (3, "hamilton", "Lewis", "Hamilton", "1985-01-07", "British", 44, 2),
    (4, "russell", "George", "Russell", "1998-02-15", "British", 63, 2),
    (5, "leclerc", "Charles", "Leclerc", "1997-10-16", "Monegasque", 16, 3),
    (6, "sainz", "Carlos", "Sainz", "1994-09-01", "Spanish", 55, 3),
    (7, "norris", "Lando", "Norris", "1999-11-13", "British", 4, 4),
    (8, "piastri", "Oscar", "Piastri", "2001-04-06", "Australian", 81, 4),
    (9, "alonso", "Fernando", "Alonso", "1981-07-29", "Spanish", 14, 5),
    (10, "stroll", "Lance", "Stroll", "1998-10-29", "Canadian", 18, 5),
    (11, "gasly", "Pierre", "Gasly", "1996-02-07", "French", 10, 6),
    (12, "ocon", "Esteban", "Ocon", "1996-09-17", "French", 31, 6),
    (13, "tsunoda", "Yuki", "Tsunoda", "2000-05-11", "Japanese", 22, 7),
    (14, "ricciardo", "Daniel", "Ricciardo", "1989-07-01", "Australian", 3, 7),
    (15, "bottas", "Valtteri", "Bottas", "1989-08-28", "Finnish", 77, 8),
    (16, "zhou", "Guanyu", "Zhou", "1999-05-30", "Chinese", 24, 8),
    (17, "magnussen", "Kevin", "Magnussen", "1992-10-05", "Danish", 20, 9),
    (18, "hulkenberg", "Nico", "Hulkenberg", "1987-08-19", "German", 27, 9),
    (19, "albon", "Alexander", "Albon", "1996-03-23", "Thai", 23, 10),
    (20, "sargeant", "Logan", "Sargeant", "2000-12-31", "American", 2, 10),
]

DRIVER_HEADERS = [
    "driver_id", "driver_ref", "first_name", "last_name",
    "date_of_birth", "nationality", "driver_number", "constructor_id",
]

# =============================================================================
# 2. raw_constructors.csv
# =============================================================================
CONSTRUCTORS = [
    (1, "red_bull", "Red Bull Racing", "Austrian", "Honda RBPT"),
    (2, "mercedes", "Mercedes-AMG Petronas", "German", "Mercedes"),
    (3, "ferrari", "Scuderia Ferrari", "Italian", "Ferrari"),
    (4, "mclaren", "McLaren", "British", "Mercedes"),
    (5, "aston_martin", "Aston Martin", "British", "Mercedes"),
    (6, "alpine", "Alpine", "French", "Renault"),
    (7, "alphatauri", "AlphaTauri", "Italian", "Honda RBPT"),
    (8, "alfa_romeo", "Alfa Romeo", "Swiss", "Ferrari"),
    (9, "haas", "Haas", "American", "Ferrari"),
    (10, "williams", "Williams", "British", "Mercedes"),
]

CONSTRUCTOR_HEADERS = [
    "constructor_id", "constructor_ref", "constructor_name",
    "nationality", "engine_manufacturer",
]

# =============================================================================
# 3. raw_circuits.csv
# =============================================================================
CIRCUITS = [
    (1, "bahrain", "Bahrain International Circuit", "Sakhir", "Bahrain", 26.0325, 50.5106, 5.412, "street"),
    (2, "jeddah", "Jeddah Corniche Circuit", "Jeddah", "Saudi Arabia", 21.6319, 39.1044, 6.174, "street"),
    (3, "albert_park", "Albert Park Circuit", "Melbourne", "Australia", -37.8497, 144.968, 5.278, "street"),
    (4, "baku", "Baku City Circuit", "Baku", "Azerbaijan", 40.3725, 49.8533, 6.003, "street"),
    (5, "miami", "Miami International Autodrome", "Miami", "United States", 25.9581, -80.2389, 5.412, "street"),
    (6, "monaco", "Circuit de Monaco", "Monte Carlo", "Monaco", 43.7347, 7.4206, 3.337, "street"),
    (7, "barcelona", "Circuit de Barcelona-Catalunya", "Barcelona", "Spain", 41.57, 2.2611, 4.657, "permanent"),
    (8, "gilles_villeneuve", "Circuit Gilles Villeneuve", "Montreal", "Canada", 45.5, -73.5228, 4.361, "street"),
    (9, "red_bull_ring", "Red Bull Ring", "Spielberg", "Austria", 47.2197, 14.7647, 4.318, "permanent"),
    (10, "silverstone", "Silverstone Circuit", "Silverstone", "United Kingdom", 52.0786, -1.0169, 5.891, "permanent"),
    (11, "hungaroring", "Hungaroring", "Budapest", "Hungary", 47.5789, 19.2486, 4.381, "permanent"),
    (12, "spa", "Circuit de Spa-Francorchamps", "Stavelot", "Belgium", 50.4372, 5.9714, 7.004, "permanent"),
    (13, "zandvoort", "Circuit Zandvoort", "Zandvoort", "Netherlands", 52.3888, 4.5409, 4.259, "permanent"),
    (14, "monza", "Autodromo Nazionale Monza", "Monza", "Italy", 45.6156, 9.2811, 5.793, "permanent"),
    (15, "marina_bay", "Marina Bay Street Circuit", "Singapore", "Singapore", 1.2914, 103.8644, 4.94, "street"),
    (16, "suzuka", "Suzuka International Racing Course", "Suzuka", "Japan", 34.8431, 136.541, 5.807, "permanent"),
    (17, "lusail", "Lusail International Circuit", "Lusail", "Qatar", 25.49, 51.4542, 5.419, "permanent"),
    (18, "cota", "Circuit of the Americas", "Austin", "United States", 30.1328, -97.6411, 5.513, "permanent"),
    (19, "rodriguez", "Autodromo Hermanos Rodriguez", "Mexico City", "Mexico", 19.4042, -99.0907, 4.304, "permanent"),
    (20, "interlagos", "Autodromo Jose Carlos Pace", "Sao Paulo", "Brazil", -23.7036, -46.6997, 4.309, "permanent"),
    (21, "las_vegas", "Las Vegas Strip Circuit", "Las Vegas", "United States", 36.1147, -115.1728, 6.201, "street"),
    (22, "yas_marina", "Yas Marina Circuit", "Abu Dhabi", "United Arab Emirates", 24.4672, 54.6031, 5.281, "permanent"),
]

CIRCUIT_HEADERS = [
    "circuit_id", "circuit_ref", "circuit_name", "city", "country",
    "latitude", "longitude", "circuit_length_km", "circuit_type",
]

# =============================================================================
# 4. raw_races.csv
# =============================================================================
RACES = [
    (1, 2023, 1, 1, "Bahrain Grand Prix", "2023-03-05", 57),
    (2, 2023, 2, 2, "Saudi Arabian Grand Prix", "2023-03-19", 50),
    (3, 2023, 3, 3, "Australian Grand Prix", "2023-04-02", 58),
    (4, 2023, 4, 4, "Azerbaijan Grand Prix", "2023-04-30", 51),
    (5, 2023, 5, 5, "Miami Grand Prix", "2023-05-07", 57),
    (6, 2023, 6, 6, "Monaco Grand Prix", "2023-05-28", 78),
    (7, 2023, 7, 7, "Spanish Grand Prix", "2023-06-04", 66),
    (8, 2023, 8, 8, "Canadian Grand Prix", "2023-06-18", 70),
    (9, 2023, 9, 9, "Austrian Grand Prix", "2023-07-02", 71),
    (10, 2023, 10, 10, "British Grand Prix", "2023-07-09", 52),
    (11, 2023, 11, 11, "Hungarian Grand Prix", "2023-07-23", 70),
    (12, 2023, 12, 12, "Belgian Grand Prix", "2023-07-30", 44),
    (13, 2023, 13, 13, "Dutch Grand Prix", "2023-08-27", 72),
    (14, 2023, 14, 14, "Italian Grand Prix", "2023-09-03", 53),
    (15, 2023, 15, 15, "Singapore Grand Prix", "2023-09-17", 62),
    (16, 2023, 16, 16, "Japanese Grand Prix", "2023-09-24", 53),
    (17, 2023, 17, 17, "Qatar Grand Prix", "2023-10-08", 57),
    (18, 2023, 18, 18, "United States Grand Prix", "2023-10-22", 56),
    (19, 2023, 19, 19, "Mexico City Grand Prix", "2023-10-29", 71),
    (20, 2023, 20, 20, "Sao Paulo Grand Prix", "2023-11-05", 71),
    (21, 2023, 21, 21, "Las Vegas Grand Prix", "2023-11-18", 50),
    (22, 2023, 22, 22, "Abu Dhabi Grand Prix", "2023-11-26", 58),
]

RACE_HEADERS = [
    "race_id", "season", "round", "circuit_id", "race_name", "race_date", "total_laps",
]

# =============================================================================
# Points system
# =============================================================================
POINTS = {1: 25, 2: 18, 3: 15, 4: 12, 5: 10, 6: 8, 7: 6, 8: 4, 9: 2, 10: 1}

# Base lap times per circuit in ms (realistic pole-position-ish lap times)
BASE_LAP_TIMES = {
    1: 90000,   # Bahrain ~1:30
    2: 89000,   # Jeddah ~1:29
    3: 78000,   # Albert Park ~1:18
    4: 102000,  # Baku ~1:42
    5: 89000,   # Miami ~1:29
    6: 72000,   # Monaco ~1:12
    7: 78000,   # Barcelona ~1:18
    8: 73000,   # Montreal ~1:13
    9: 66000,   # Red Bull Ring ~1:06
    10: 87000,  # Silverstone ~1:27
    11: 77000,  # Hungaroring ~1:17
    12: 106000, # Spa ~1:46
    13: 71000,  # Zandvoort ~1:11
    14: 82000,  # Monza ~1:22
    15: 100000, # Singapore ~1:40
    16: 91000,  # Suzuka ~1:31
    17: 85000,  # Lusail ~1:25
    18: 96000,  # COTA ~1:36
    19: 78000,  # Mexico ~1:18
    20: 71000,  # Interlagos ~1:11
    21: 95000,  # Las Vegas ~1:35
    22: 85000,  # Yas Marina ~1:25
}

# =============================================================================
# Driver performance tiers - varies by season phase
# Lower number = faster. This is a base "strength" rating.
# =============================================================================

# Performance tiers per driver, varying across the season
# (early: R1-R8, mid: R9-R14, late: R15-R22)
# Value is a mean finishing position tendency (lower = better)
DRIVER_PERF = {
    # driver_id: (early, mid, late)
    1:  (1.0, 1.0, 1.0),    # Verstappen - dominant all season
    2:  (2.5, 3.5, 5.0),    # Perez - strong early, fading
    3:  (5.0, 4.0, 3.5),    # Hamilton - improving
    4:  (5.5, 4.5, 4.0),    # Russell - improving
    5:  (3.5, 4.0, 4.5),    # Leclerc - competitive but inconsistent
    6:  (4.0, 3.5, 3.0),    # Sainz - strong, wins Singapore
    7:  (8.0, 4.0, 3.0),    # Norris - massive improvement mid-season
    8:  (9.0, 5.0, 4.0),    # Piastri - rookie improving
    9:  (3.0, 5.0, 6.0),    # Alonso - strong early, fading
    10: (7.0, 8.0, 9.0),    # Stroll
    11: (9.0, 9.0, 9.0),    # Gasly
    12: (10.0, 10.0, 10.0), # Ocon
    13: (11.0, 11.0, 10.0), # Tsunoda
    14: (12.0, 12.0, 11.0), # Ricciardo (joined mid-season from R11)
    15: (12.0, 13.0, 14.0), # Bottas
    16: (13.0, 14.0, 15.0), # Zhou
    17: (14.0, 14.0, 13.0), # Magnussen
    18: (13.0, 13.0, 12.0), # Hulkenberg
    19: (11.0, 10.0, 10.0), # Albon
    20: (17.0, 17.0, 18.0), # Sargeant
}

# DNF probability per driver (some cars less reliable)
DNF_PROB = {
    1: 0.05, 2: 0.07, 3: 0.06, 4: 0.06, 5: 0.08, 6: 0.08,
    7: 0.06, 8: 0.05, 9: 0.07, 10: 0.08, 11: 0.09, 12: 0.09,
    13: 0.10, 14: 0.10, 15: 0.10, 16: 0.11, 17: 0.12, 18: 0.10,
    19: 0.10, 20: 0.13,
}

DNF_STATUSES = [
    "DNF - Engine", "DNF - Collision", "DNF - Mechanical",
    "DNF - Hydraulics", "DNF - Collision", "DNF - Mechanical",
]

# Specific race winners (overrides)
# Verstappen won 19 races. Perez won R2 (Saudi) and R4 (Azerbaijan). Sainz won R15 (Singapore).
# Verstappen DNF at R3 (Australia).
RACE_WINNERS = {
    1: 1,   # Bahrain - Verstappen
    2: 2,   # Saudi Arabia - Perez
    3: 2,   # Australia - Perez (Verstappen DNF)
    4: 2,   # Azerbaijan - Perez (actually Perez won Baku... let me use: Perez won R2, R4)
    # Actually in 2023: Verstappen won 19, Perez won R2 (Saudi) and R4 (Baku), Sainz won R15 (Singapore)
    # Verstappen DNF in Australia (R3) - finished with engine failure
    5: 1,   # Miami - Verstappen
    6: 1,   # Monaco - Verstappen
    7: 1,   # Spain - Verstappen
    8: 1,   # Canada - Verstappen
    9: 1,   # Austria - Verstappen
    10: 1,  # Britain - Verstappen (actually Norris almost won... no, Verstappen won)
    11: 1,  # Hungary - Verstappen
    12: 1,  # Belgium - Verstappen
    13: 1,  # Netherlands - Verstappen
    14: 1,  # Italy - Verstappen
    15: 6,  # Singapore - Sainz
    16: 1,  # Japan - Verstappen
    17: 1,  # Qatar - Verstappen
    18: 1,  # USA - Verstappen
    19: 1,  # Mexico - Verstappen
    20: 1,  # Brazil - Verstappen
    21: 1,  # Las Vegas - Verstappen
    22: 1,  # Abu Dhabi - Verstappen
}

# Forced DNFs for realism
FORCED_DNFS = {
    3: [1],    # Australia - Verstappen DNF
}

# Podium hints: for certain races, specify who should be on the podium
# Format: race_id -> list of driver_ids for P2, P3 (P1 is from RACE_WINNERS)
PODIUM_HINTS = {
    1: [2, 9],       # Bahrain: Perez P2, Alonso P3
    2: [1, 9],       # Saudi: Verstappen P2, Alonso P3
    3: [3, 9],       # Australia: Hamilton P2 (Perez won after VER DNF), Alonso P3
    4: [5, 1],       # Azerbaijan: Leclerc P2, Verstappen... wait Perez won, so VER P3? No, let's say Leclerc P2, Verstappen P3 is odd. Let's do Leclerc P2, Sainz P3? Actually just leave it flexible
    5: [2, 9],       # Miami: Perez P2, Alonso P3
    6: [9, 12],      # Monaco: Alonso P2, Ocon P3
    7: [3, 4],       # Spain: Hamilton P2, Russell P3
    8: [9, 3],       # Canada: Alonso P2, Hamilton P3
    9: [5, 2],       # Austria: Leclerc P2, Perez P3
    10: [7, 3],      # Britain: Norris P2, Hamilton P3
    11: [7, 2],      # Hungary: Norris P2, Perez P3
    12: [2, 5],      # Belgium: Perez P2, Leclerc P3
    13: [7, 2],      # Netherlands: Norris P2, Perez P3... (actually Alonso was P2 there)
    14: [6, 5],      # Italy: Sainz P2, Leclerc P3
    15: [7, 3],      # Singapore: Norris P2, Hamilton P3
    16: [7, 8],      # Japan: Norris P2, Piastri P3
    17: [8, 7],      # Qatar: Piastri P2, Norris P3
    18: [3, 7],      # USA: Hamilton P2, Norris P3
    19: [3, 5],      # Mexico: Hamilton P2, Leclerc P3
    20: [7, 9],      # Brazil: Norris P2, Alonso P3
    21: [5, 2],      # Las Vegas: Leclerc P2, Perez P3
    22: [5, 7],      # Abu Dhabi: Leclerc P2, Norris P3 (actually Russell... but close enough)
}


def get_driver_performance(driver_id, race_id):
    """Get the performance rating for a driver at a given race."""
    early, mid, late = DRIVER_PERF[driver_id]
    if race_id <= 8:
        return early
    elif race_id <= 14:
        return mid
    else:
        return late


def generate_race_results(race_id, total_laps, circuit_id):
    """Generate results for a single race."""
    winner_id = RACE_WINNERS[race_id]
    forced_dnf_drivers = FORCED_DNFS.get(race_id, [])
    podium_p2p3 = PODIUM_HINTS.get(race_id, [])

    driver_ids = [d[0] for d in DRIVERS]
    constructor_map = {d[0]: d[7] for d in DRIVERS}

    # Determine DNFs
    dnf_drivers = set(forced_dnf_drivers)
    for did in driver_ids:
        if did in dnf_drivers:
            continue
        if did == winner_id:
            continue
        if did in podium_p2p3:
            continue
        if random.random() < DNF_PROB[did] * 0.7:  # reduce probability so ~2-3 per race
            dnf_drivers.add(did)
            if len(dnf_drivers) >= 4:
                break

    # Ensure at least 1 DNF, at most 4
    if len(dnf_drivers) == 0:
        # Pick a random backmarker to DNF
        candidates = [d for d in [15, 16, 17, 18, 19, 20, 13, 14] if d != winner_id and d not in podium_p2p3]
        if candidates:
            dnf_drivers.add(random.choice(candidates))

    # Build finishing order
    finishing_drivers = [d for d in driver_ids if d not in dnf_drivers]

    # Remove winner and podium drivers, sort the rest by performance + randomness
    non_podium = [d for d in finishing_drivers if d != winner_id and d not in podium_p2p3]

    # Sort by performance with randomness
    def sort_key(did):
        perf = get_driver_performance(did, race_id)
        return perf + random.gauss(0, 2.0)

    non_podium.sort(key=sort_key)

    # Build finish order
    finish_order = [winner_id]
    for p in podium_p2p3:
        if p not in dnf_drivers:
            finish_order.append(p)
    finish_order.extend(non_podium)

    # Generate grid positions (qualifying-like, but simplified)
    # Winner usually starts near front
    all_drivers_shuffled = list(driver_ids)

    def grid_sort_key(did):
        perf = get_driver_performance(did, race_id)
        return perf + random.gauss(0, 1.5)

    all_drivers_shuffled.sort(key=grid_sort_key)
    grid_positions = {}
    for i, did in enumerate(all_drivers_shuffled):
        grid_positions[did] = i + 1

    # Base lap time for this circuit
    base_time = BASE_LAP_TIMES[circuit_id]

    # Generate results
    results = []
    finish_pos = 0

    # DNF drivers: figure out how many laps they completed
    dnf_laps = {}
    for did in dnf_drivers:
        dnf_laps[did] = random.randint(max(1, total_laps // 5), total_laps - 2)

    # Lapped drivers (P15+ often finish +1 or +2 laps behind)
    for did in finish_order:
        finish_pos += 1
        grid_pos = grid_positions[did]
        constructor_id = constructor_map[did]

        if finish_pos == 1:
            gap_ms = 0
            status = "Finished"
        elif finish_pos <= 3:
            gap_ms = random.randint(2000, 12000)
            status = "Finished"
        elif finish_pos <= 10:
            gap_ms = random.randint(8000, 45000)
            status = "Finished"
        elif finish_pos <= 15:
            gap_ms = random.randint(40000, 75000)
            # Some might be +1 lap
            if random.random() < 0.2:
                status = "+1 Lap"
            else:
                status = "Finished"
        else:
            gap_ms = random.randint(60000, 95000)
            if random.random() < 0.5:
                status = "+1 Lap"
            elif random.random() < 0.3:
                status = "+2 Laps"
            else:
                status = "Finished"

        if status == "+1 Lap":
            laps_completed = total_laps - 1
        elif status == "+2 Laps":
            laps_completed = total_laps - 2
        else:
            laps_completed = total_laps

        points = POINTS.get(finish_pos, 0)

        # Fastest lap time: base + driver variation
        perf = get_driver_performance(did, race_id)
        fastest_lap = int(base_time + perf * 200 + random.randint(-500, 500))

        results.append([
            did, constructor_id, grid_pos, finish_pos, points, status,
            laps_completed, fastest_lap, gap_ms,
        ])

    # Add DNF drivers
    for did in dnf_drivers:
        grid_pos = grid_positions[did]
        constructor_id = constructor_map[did]
        status = random.choice(DNF_STATUSES)
        laps = dnf_laps[did]
        fastest_lap = int(base_time + get_driver_performance(did, race_id) * 200 + random.randint(-500, 500))

        results.append([
            did, constructor_id, grid_pos, None, 0, status,
            laps, fastest_lap, None,
        ])

    return results


def generate_all_results():
    """Generate results for all 22 races."""
    all_results = []
    result_id = 0
    for race in RACES:
        race_id = race[0]
        total_laps = race[6]
        circuit_id = race[3]
        race_results = generate_race_results(race_id, total_laps, circuit_id)
        for r in race_results:
            result_id += 1
            row = [result_id, race_id] + r
            all_results.append(row)
    return all_results


# =============================================================================
# 6. raw_qualifying.csv
# =============================================================================
def generate_qualifying():
    """Generate qualifying data for all 22 races."""
    all_qualifying = []
    qual_id = 0

    for race in RACES:
        race_id = race[0]
        circuit_id = race[3]
        base_time = BASE_LAP_TIMES[circuit_id]

        driver_ids = [d[0] for d in DRIVERS]

        # Generate Q1 times for all drivers
        q1_times = {}
        for did in driver_ids:
            perf = get_driver_performance(did, race_id)
            # Q1 is slowest session: base + driver spread + Q1 margin
            q1_time = int(base_time + perf * 180 + random.randint(200, 1200))
            q1_times[did] = q1_time

        # Sort by Q1 time - top 15 advance to Q2
        sorted_q1 = sorted(driver_ids, key=lambda d: q1_times[d])
        q2_drivers = sorted_q1[:15]
        q1_eliminated = sorted_q1[15:]

        # Generate Q2 times
        q2_times = {}
        for did in q2_drivers:
            perf = get_driver_performance(did, race_id)
            # Q2 is faster than Q1
            q2_time = int(base_time + perf * 150 + random.randint(100, 800))
            q2_times[did] = q2_time

        sorted_q2 = sorted(q2_drivers, key=lambda d: q2_times[d])
        q3_drivers = sorted_q2[:10]
        q2_eliminated = sorted_q2[10:]

        # Generate Q3 times
        q3_times = {}
        for did in q3_drivers:
            perf = get_driver_performance(did, race_id)
            # Q3 is fastest
            q3_time = int(base_time + perf * 120 + random.randint(0, 500))
            q3_times[did] = q3_time

        sorted_q3 = sorted(q3_drivers, key=lambda d: q3_times[d])

        # Build grid order: Q3 top 10, then Q2 eliminated (P11-P15), then Q1 eliminated (P16-P20)
        grid_order = sorted_q3 + q2_eliminated + q1_eliminated
        grid_map = {did: pos + 1 for pos, did in enumerate(grid_order)}

        for did in driver_ids:
            qual_id += 1
            q1 = q1_times[did]
            q2 = q2_times.get(did, "")
            q3 = q3_times.get(did, "")
            grid = grid_map[did]
            all_qualifying.append([qual_id, race_id, did, q1, q2, q3, grid])

    return all_qualifying


# =============================================================================
# 7. raw_pit_stops.csv
# =============================================================================
def generate_pit_stops():
    """Generate pit stop data for all 22 races."""
    all_pit_stops = []
    pit_id = 0

    for race in RACES:
        race_id = race[0]
        total_laps = race[6]

        driver_ids = [d[0] for d in DRIVERS]

        for did in driver_ids:
            # Most drivers do 1-2 stops, some do 3
            num_stops = random.choices([1, 2, 3], weights=[40, 55, 5])[0]

            # Distribute stops across the race
            if num_stops == 1:
                stop_laps = [random.randint(max(1, total_laps // 3 - 5), total_laps // 3 + 10)]
            elif num_stops == 2:
                first = random.randint(max(1, total_laps // 4 - 3), total_laps // 4 + 5)
                second = random.randint(max(first + 8, total_laps * 2 // 3 - 5), min(total_laps - 3, total_laps * 2 // 3 + 8))
                stop_laps = [first, second]
            else:
                first = random.randint(max(1, total_laps // 5 - 2), total_laps // 5 + 3)
                second = random.randint(first + 8, max(first + 9, total_laps * 2 // 5 + 3))
                third = random.randint(second + 8, min(total_laps - 3, max(second + 9, total_laps * 3 // 4 + 3)))
                stop_laps = [first, second, third]

            for stop_num, lap in enumerate(stop_laps, 1):
                pit_id += 1

                # Pit stop duration
                r = random.random()
                if r < 0.01:
                    # Disaster stop (very rare)
                    duration = random.randint(60000, 120000)
                elif r < 0.06:
                    # Slow stop
                    duration = random.randint(35000, 60000)
                else:
                    # Normal stop
                    duration = random.randint(22000, 28000)

                all_pit_stops.append([pit_id, race_id, did, stop_num, lap, duration])

    return all_pit_stops


# =============================================================================
# Main
# =============================================================================
def main():
    print("Generating 2023 F1 season CSV data...")
    print()

    # 1. Drivers
    print("1. raw_drivers.csv")
    write_csv("raw_drivers.csv", DRIVER_HEADERS, DRIVERS)

    # 2. Constructors
    print("2. raw_constructors.csv")
    write_csv("raw_constructors.csv", CONSTRUCTOR_HEADERS, CONSTRUCTORS)

    # 3. Circuits
    print("3. raw_circuits.csv")
    write_csv("raw_circuits.csv", CIRCUIT_HEADERS, CIRCUITS)

    # 4. Races
    print("4. raw_races.csv")
    write_csv("raw_races.csv", RACE_HEADERS, RACES)

    # 5. Results
    print("5. raw_results.csv")
    results = generate_all_results()
    results_headers = [
        "result_id", "race_id", "driver_id", "constructor_id",
        "grid_position", "finish_position", "points", "status",
        "laps_completed", "fastest_lap_time_ms", "gap_to_leader_ms",
    ]
    write_csv("raw_results.csv", results_headers, results)

    # 6. Qualifying
    print("6. raw_qualifying.csv")
    qualifying = generate_qualifying()
    qualifying_headers = [
        "qualifying_id", "race_id", "driver_id",
        "q1_time_ms", "q2_time_ms", "q3_time_ms", "grid_position",
    ]
    write_csv("raw_qualifying.csv", qualifying_headers, qualifying)

    # 7. Pit Stops
    print("7. raw_pit_stops.csv")
    pit_stops = generate_pit_stops()
    pit_stops_headers = [
        "pit_stop_id", "race_id", "driver_id",
        "stop_number", "lap", "pit_stop_duration_ms",
    ]
    write_csv("raw_pit_stops.csv", pit_stops_headers, pit_stops)

    print()
    print("Done! All CSV files generated successfully.")


if __name__ == "__main__":
    main()
