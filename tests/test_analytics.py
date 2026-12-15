import unittest
from insightnexus.analytics import climate, attendance, retail
from insightnexus.fixtures import generate
from insightnexus.report import report, encode
from insightnexus.quality import parse_date

class AnalyticsTests(unittest.TestCase):
    def test_dates(self):
        for value in ["2024-02-30","2024-2-01","2024-13-01","2024-01-01T00:00:00",None,20240101]:
            with self.subTest(value=value), self.assertRaises(ValueError):parse_date(value)
        self.assertEqual(parse_date("2024-02-29").day,29)

    def test_climate_celsius(self):
        out=climate([{"date":"2023-01-01","region":"North Coast","celsius":-10},
                     {"date":"2023-01-02","region":"North Coast","celsius":20},
                     {"date":"bad","region":"North Coast","celsius":8},
                     {"date":"2023-02-01","region":"North Coast","celsius":None},
                     {"date":"2023-03-01","region":"North Coast","celsius":float("nan")}])
        self.assertEqual(out["unit"],"°C")
        self.assertEqual(out["groups"][0]["points"][0]["value"],5)
        self.assertIsNone(out["groups"][0]["points"][1]["value"])
        self.assertEqual(out["quality"]["excluded"],3)

    def test_attendance(self):
        rows=[{"appointment":"2023-01-02","scheduled":"2023-01-01","clinic":"Clinic A","attended":True},
              {"appointment":"2023-01-02","scheduled":"2023-01-02","clinic":"Clinic A","attended":False},
              {"appointment":"2023-01-02","scheduled":"2023-01-03","clinic":"Clinic A","attended":False},
              {"appointment":"2023-01-02","scheduled":"2023-01-01","clinic":"Clinic A","attended":"False"}]
        out=attendance(rows); point=out["groups"][0]["points"][0]
        self.assertEqual((point["value"],point["attended"],point["n"],point["mean_wait_days"]),(50,1,2,.5))
        self.assertEqual(out["quality"]["reasons"],{"invalid_attendance":1,"negative_wait":1})

    def test_retail_exact_raw_units(self):
        rows=[{"date":"2023-01-01","category":"Books","sales":x} for x in [0.1,0.2,120.25,-1,"bad",0.001]]
        out=retail(rows)
        self.assertEqual(out["groups"][0]["points"][0]["value"],120.55)
        self.assertEqual(out["unit"],"sales units")
        self.assertEqual(out["quality"]["excluded"],3)

    def test_retail_precision_uses_original_text(self):
        rows=[{"date":"2023-01-01","category":"Books","sales":value}
              for value in ["0.01","0.0100000000000000000001","-1e-350"]]
        out=retail(rows)
        point=out["groups"][0]["points"][0]
        self.assertEqual((point["value"],point["n"]),(.01,1))
        self.assertEqual(out["quality"]["reasons"],{"negative_sales":1,"sales_precision":1})

    def test_zero_vs_missing(self):
        out=retail([{"date":"2023-01-01","category":"Books","sales":0}])
        self.assertEqual(out["groups"][0]["points"][0]["value"],0)
        self.assertIsNone(out["groups"][0]["points"][1]["value"])

    def test_empty(self):
        for fn in [climate,attendance,retail]:
            out=fn([])
            self.assertEqual(out["quality"]["valid"],0)
            self.assertTrue(all(p["value"] is None for g in out["groups"] for p in g["points"]))

    def test_bounds_and_label(self):
        out=climate([{"date":"2022-01-01","region":"North Coast","celsius":5},
                     {"date":"2023-01-01","region":"unapproved","celsius":5}])
        self.assertEqual(out["quality"]["reasons"],{"invalid_region":1,"outside_period":1})

    def test_fixture_counts(self):
        data=report()
        self.assertEqual(data["domains"]["climate"]["quality"]["valid"],107)
        self.assertEqual(data["domains"]["attendance"]["quality"]["valid"],3240)
        self.assertEqual(data["domains"]["retail"]["quality"]["valid"],2700)
        for d in data["domains"].values():
            q=d["quality"]
            self.assertEqual(q["excluded"],2)
            self.assertEqual(sum(p["n"] for g in d["groups"] for p in g["points"]),q["valid"])
            self.assertEqual(sum(q["reasons"].values()),q["excluded"])
        self.assertIsNone(data["domains"]["climate"]["groups"][1]["points"][18]["value"])

    def test_deterministic(self):
        self.assertEqual(generate(),generate())
        self.assertNotEqual(generate(),generate(8))
        self.assertEqual(encode(),encode())
        self.assertNotIn("PatientId",encode())

if __name__=="__main__":unittest.main()
