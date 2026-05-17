from faker import Faker
import pandas as pd
import json
import random
from datetime import timedelta

fake = Faker()


# -------------------------
# USERS (JSON)
# -------------------------
def generate_fake_users():
    users = []

    for i in range(100):
        users.append({
            "user_id": i,
            "name": fake.name(),
            "country": random.choice(["FR", "DE", "ES", "IT", "US", "CA", "LB"]),
            "signup_date": fake.date_this_year().isoformat()
        })

    # inject noise
    for u in users:
        if random.random() < 0.1:
            u["name"] = None

        if random.random() < 0.2:
            u["country"] = random.choice(["France", "france", "FR", "DE", "Germany"])

        if random.random() < 0.1:
            u["signup_date"] = ""

    # duplicates
    users += random.sample(users, 10)
    random.shuffle(users)

    with open("./data/raw/users.json", "w") as f:
        json.dump(users, f, indent=2)

    return users


# -------------------------
# STATIONS (CSV)
# -------------------------
def generate_fake_stations():
    stations = []

    for i in range(50):
        stations.append({
            "station_id": i,
            "city": random.choice(["Paris", "Berlin", "Madrid", "Rome", "Toronto"]),
            "country": random.choice(["FR", "DE", "ES", "IT", "US", "CA", "LB"]),
            "operator": random.choice(["Tesla", "Ionity", "Shell", "FastCharge"])
        })

    # inject noise
    for s in stations:
        if random.random() < 0.1:
            s["city"] = " " + s["city"] + " "

        if random.random() < 0.2:
            s["country"] = random.choice(["FR", "France", "FRANCE", "DE", "Germany"])

        if random.random() < 0.1:
            s["operator"] = None

    # duplicates
    stations += random.sample(stations, 5)
    random.shuffle(stations)

    df = pd.DataFrame(stations)
    df.to_csv("./data/raw/stations.csv", index=False)

    return stations


# -------------------------
# SESSIONS (CSV)
# -------------------------
def generate_fake_sessions(users, stations):
    sessions = []

    user_ids = [u["user_id"] for u in users]
    station_ids = [s["station_id"] for s in stations]

    for i in range(200):
        start = fake.date_time_this_year()
        end = start + timedelta(minutes=random.randint(-30, 180))

        sessions.append({
            "session_id": i,
            "user_id": random.choice(user_ids),
            "station_id": random.choice(station_ids),
            "kwh": round(random.uniform(2, 80), 2),
            "cost": round(random.uniform(5, 40), 2),
            "start_time": start.isoformat(),
            "end_time": end.isoformat()
        })

    # inject noise
    for s in sessions:
        if random.random() < 0.1:
            s["kwh"] = None

        if random.random() < 0.1:
            s["cost"] = None

        if random.random() < 0.05:
            s["end_time"] = ""

        if random.random() < 0.05:
            s["end_time"] = s["start_time"]

    # duplicates
    sessions += random.sample(sessions, 10)
    random.shuffle(sessions)

    df = pd.DataFrame(sessions)
    df.to_csv("./data/raw/sessions.csv", index=False)

    return sessions


# -------------------------
# RUN EVERYTHING
# -------------------------
if __name__ == "__main__":
    users = generate_fake_users()
    stations = generate_fake_stations()
    generate_fake_sessions(users, stations)