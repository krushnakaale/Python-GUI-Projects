import unittest,tempfile
from pathlib import Path
from datetime import datetime,timedelta
from alarm_logic import Alarms
class TestAlarm(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.path=Path(self.tmp.name)/'alarms.json'; self.a=Alarms(self.path); self.now=datetime(2026,12,5,7,30)
    def test_save(self):
        self.a.add('07:30','Study'); self.assertEqual(Alarms(self.path).items[0]['label'],'Study')
    def test_invalid(self):
        with self.assertRaises(ValueError): self.a.add('25:00','')
    def test_due_once(self):
        self.a.add('07:30',''); self.assertEqual(len(self.a.due(self.now)),1); self.assertEqual(self.a.due(self.now),[])
    def test_daily(self):
        self.a.add('07:30',''); self.a.due(self.now); self.assertEqual(len(self.a.due(self.now+timedelta(days=1))),1)
    def test_toggle(self):
        a=self.a.add('07:30',''); self.a.toggle(a['id']); self.assertEqual(self.a.due(self.now),[])
    def test_delete(self):
        a=self.a.add('07:30',''); self.a.delete(a['id']); self.assertEqual(self.a.items,[])
    def test_snooze(self):
        a=self.a.add('07:30',''); self.a.due(self.now); self.a.snooze(a['id'],self.now); self.assertEqual(self.a.due(self.now+timedelta(minutes=4)),[]); self.assertEqual(len(self.a.due(self.now+timedelta(minutes=5))),1)
