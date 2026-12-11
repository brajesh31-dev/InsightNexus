"""Fictional fixtures only; no original data is read."""
from datetime import date, timedelta
from random import Random

SEED = 7312026
REGIONS = ("North Coast", "Central Plains", "Southern Ridge")
CLINICS = ("Clinic A", "Clinic B", "Clinic C")
CATEGORIES = ("Books", "Home", "Office")
START = date(2023,1,1)
END = date(2025,12,31)

def generate(seed=SEED):
    rng = Random(seed)
    climate, attendance, retail = [], [], []
    for year in range(2023,2026):
        for month in range(1,13):
            d = date(year,month,1).isoformat()
            for i,region in enumerate(REGIONS):
                if (year,month,i) == (2024,7,1):
                    continue
                climate.append({"date":d,"region":region,
                    "celsius":round(7+i*5+(month if month<=6 else 13-month)*1.4+rng.uniform(-1,1),2)})
            for clinic in CLINICS:
                for _ in range(30):
                    day=date(year,month,rng.randint(1,28))
                    scheduled=day-timedelta(days=rng.randint(0,24))
                    attendance.append({"appointment":day.isoformat(),"scheduled":scheduled.isoformat(),
                        "clinic":clinic,"attended":rng.random()>=.18})
            for category in CATEGORIES:
                for _ in range(25):
                    day=date(year,month,rng.randint(1,28))
                    retail.append({"date":day.isoformat(),"category":category,"sales":round(rng.uniform(8,350),2)})
    climate += [{"date":"2024-02-30","region":REGIONS[0],"celsius":17},
                {"date":"2024-03-01","region":REGIONS[0],"celsius":None}]
    attendance += [{"appointment":"bad","scheduled":"2024-01-01","clinic":CLINICS[0],"attended":True},
                   {"appointment":"2024-02-01","scheduled":"2024-02-02","clinic":CLINICS[0],"attended":False}]
    retail += [{"date":"2024-13-01","category":CATEGORIES[0],"sales":22},
               {"date":"2024-02-01","category":CATEGORIES[0],"sales":"bad"}]
    return {"climate":climate,"attendance":attendance,"retail":retail}
