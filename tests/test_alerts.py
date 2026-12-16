import unittest
from datetime import datetime, timedelta, timezone

from kennelpulse.alerts import Monitor
from kennelpulse.demo import DOGS, SCENARIO, readings


def at(seconds):
    return datetime(2027, 1, 15, 10, tzinfo=timezone.utc) + timedelta(seconds=seconds)


class AlertTests(unittest.TestCase):
    def test_january_replay(self):
        monitors = {key: Monitor(db) for key, (_, db) in DOGS.items()}
        changes = []
        previous = None
        for step, mode in enumerate(SCENARIO):
            now = at(step * 5)
            for event in readings(now, mode):
                monitor = monitors[event["kennelId"]]
                self.assertEqual(event["version"], 1)
                stamp = datetime.fromisoformat(event["observedAt"])
                self.assertEqual(stamp, now)
                monitor.update(stamp, event["noiseDb"], event["temperatureC"], received_at=now)
            for key in ("11", "13"):
                self.assertEqual(monitors[key].status, "Calm")
                self.assertEqual(monitors[key].last_received, now)
            rex = monitors["12"]
            current = (rex.status, rex.reason, rex.stale(now))
            if current != previous:
                changes.append((step * 5, *current))
                previous = current
        self.assertEqual(changes, [
            (0, "Calm", None, False),
            (30, "Watch", "noise", False),
            (40, "Alert", "noise", False),
            (65, "Alert", "noise", True),
            (75, "Alert", "noise", False),
            (80, "Calm", None, False),
            (90, "Watch", "heat", False),
            (100, "Alert", "heat", False),
            (110, "Calm", None, False),
        ])

    def test_same_noise_different_dogs(self):
        luna, milo = Monitor(45), Monitor(55)
        for t in (0, 5, 10, 15):
            for dog in (luna, milo):
                dog.update(at(t), 60, 22, received_at=at(t))
        self.assertEqual((luna.status, milo.status), ("Alert", "Calm"))

    def test_heat_threshold_and_combined_cause(self):
        dog = Monitor(50)
        dog.update(at(0), 64, 29.9, received_at=at(0))
        self.assertEqual(dog.status, "Calm")
        dog.update(at(5), 50, 30, received_at=at(5))
        dog.update(at(10), 50, 30, received_at=at(10))
        self.assertEqual((dog.status, dog.reason), ("Watch", "heat"))
        dog.update(at(15), 65, 30, received_at=at(15))
        self.assertEqual(dog.reason, "noise + heat")

    def test_duplicates_and_old_data_do_not_advance_the_counter(self):
        dog = Monitor(50)
        dog.update(at(0), 50, 22, received_at=at(0))
        for t in (5, 5, 3, 5):
            dog.update(at(t), 70, 22, received_at=at(t))
        self.assertEqual(dog.status, "Calm")
        self.assertEqual(dog.last_received, at(5))
        self.assertTrue(dog.stale(at(20)))

    def test_gap_breaks_a_run_of_high_readings(self):
        dog = Monitor(50)
        for t in (0, 5, 10):
            dog.update(at(t), 70, 22, received_at=at(t))
        self.assertFalse(dog.stale(at(24)))
        self.assertTrue(dog.stale(at(25)))
        dog.update(at(25), 70, 22, received_at=at(25))
        self.assertEqual(dog.status, "Watch")

    def test_gap_or_one_quiet_sample_cannot_clear_an_alert(self):
        dog = Monitor(50)
        for t in (0, 5, 10, 15):
            dog.update(at(t), 70, 22, received_at=at(t))
        for t, db in [(20, 50), (35, 50), (40, 70), (45, 70), (50, 50)]:
            dog.update(at(t), db, 22, received_at=at(t))
            self.assertEqual(dog.status, "Alert")
        dog.update(at(55), 50, 22, received_at=at(55))
        self.assertEqual(dog.status, "Calm")

    def test_replaying_old_readings_uses_the_receiving_clock(self):
        dog = Monitor(50)
        dog.update(at(0), 50, 22, received_at=at(3600))
        dog.update(at(0), 70, 22, received_at=at(3614))
        self.assertFalse(dog.stale(at(3614)))
        self.assertTrue(dog.stale(at(3615)))
        dog.update(at(5), 50, 22, received_at=at(3625))
        self.assertFalse(dog.stale(at(3625)))
