"""
generate_mock_data.py
Creates patients.csv, visits.csv, and labs.csv for the Mini-Clarity project.

Design notes (so you understand WHY the data looks the way it does):
- patient_id is the shared key across all three tables.
- Some patients have MORE THAN ONE visit (realistic — people come back).
- Each patient has exactly one lab record (keeps the first JOIN simple).
- Wait time has a built-in (noisy) relationship with blood pressure,
  so your analysis later has a real pattern to find.
"""

import csv
import random

random.seed(42)  # keeps results reproducible every time you run this

NUM_PATIENTS = 1000
DEPARTMENTS = ["Cardiology", "Pediatrics", "Family Medicine", "Orthopedics", "Dermatology"]
FIRST_NAMES = ["James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael", "Linda",
               "David", "Elizabeth", "William", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
               "Thomas", "Sarah", "Charles", "Karen"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
              "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas"]

# ---------- 1. PATIENTS ----------
patients = []
for pid in range(1, NUM_PATIENTS + 1):
    patients.append({
        "patient_id": pid,
        "first_name": random.choice(FIRST_NAMES),
        "last_name": random.choice(LAST_NAMES),
        "age": random.randint(18, 85),
        "sex": random.choice(["M", "F"]),
        "distance_km": round(random.uniform(0.5, 40.0), 1),
    })

# ---------- 2. LABS (one record per patient) ----------
labs = []
for pid in range(1, NUM_PATIENTS + 1):
    # Give ~35% of patients "high" blood pressure, the rest normal-ish
    is_high_bp = random.random() < 0.35
    if is_high_bp:
        systolic = random.randint(140, 179)
        diastolic = random.randint(90, 110)
    else:
        systolic = random.randint(100, 138)
        diastolic = random.randint(65, 88)

    labs.append({
        "lab_id": pid,
        "patient_id": pid,
        "systolic_bp": systolic,
        "diastolic_bp": diastolic,
        "cholesterol": random.randint(150, 260),
        "_is_high_bp": is_high_bp,  # helper flag, stripped before saving
    })

# ---------- 3. VISITS (each patient has 1-3 visits) ----------
visits = []
visit_id = 1
for pid in range(1, NUM_PATIENTS + 1):
    num_visits = random.choice([1, 1, 2, 2, 3])  # weighted toward 1-2 visits
    patient_is_high_bp = labs[pid - 1]["_is_high_bp"]

    patient_distance = patients[pid - 1]["distance_km"]

    for _ in range(num_visits):
        # Base wait time, then nudge it up (with noise) if patient has high BP
        base_wait = random.randint(10, 45)
        if patient_is_high_bp:
            base_wait += random.randint(5, 25)  # the "signal" to discover
        wait_time = max(5, base_wait + random.randint(-8, 8))  # add noise

        # No-show probability rises with distance and wait time (realistic pattern),
        # plus a baseline random chance so it's not perfectly predictable.
        no_show_probability = 0.08 + (patient_distance / 40.0) * 0.25 + (wait_time / 70.0) * 0.20
        no_show = random.random() < no_show_probability

        visits.append({
            "visit_id": visit_id,
            "patient_id": pid,
            "visit_date": f"2026-0{random.randint(1,7)}-{random.randint(1,28):02d}",
            "department": random.choice(DEPARTMENTS),
            "wait_time_minutes": wait_time,
            "no_show": no_show,
        })
        visit_id += 1

# Strip helper column before saving
for lab in labs:
    del lab["_is_high_bp"]

# ---------- WRITE CSVs ----------
def write_csv(filename, rows, fieldnames):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

write_csv("patients.csv", patients, ["patient_id", "first_name", "last_name", "age", "sex", "distance_km"])
write_csv("labs.csv", labs, ["lab_id", "patient_id", "systolic_bp", "diastolic_bp", "cholesterol"])
write_csv("visits.csv", visits, ["visit_id", "patient_id", "visit_date", "department", "wait_time_minutes", "no_show"])

print(f"Generated {len(patients)} patients, {len(labs)} lab records, {len(visits)} visits.")
