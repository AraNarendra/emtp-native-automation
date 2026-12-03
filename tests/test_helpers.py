import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate_rlc',ROOT/'scripts/validate_rlc.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class Tests(unittest.TestCase):
    def test_initial_slope_and_damping(self):
        for r in (10, 2*(.1/.0001)**.5, 100):
            self.assertEqual(mod.current(0,r,.1,.0001,100),0)
            self.assertAlmostEqual(mod.current(1e-9,r,.1,.0001,100)/1e-9,1000,places=2)
            self.assertLess(abs(mod.current(5,r,.1,.0001,100)),1e-8)

    def test_validator_pass_fail(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'wave.csv'
            for scale, code in ((1,0),(1.2,1)):
                with f.open('w',newline='') as h:
                    w=csv.writer(h); w.writerow(['time_s','current_a'])
                    for k in range(1001):
                        t=k/10000
                        w.writerow([t,scale*mod.current(t,10,.1,.0001,100)])
                p=subprocess.run([sys.executable,str(ROOT/'scripts/validate_rlc.py'),str(f)],capture_output=True,text=True)
                self.assertEqual(p.returncode,code,p.stderr)
                self.assertEqual(json.loads(p.stdout)['passed'],code==0)

    def test_discovery(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'fake-emtp'; root.mkdir()
            (root/'emtpopt.exe').touch(); (root/'sample.dwj').touch(); (root/'sample.py').touch()
            out=Path(d)/'report.json'
            p=subprocess.run([sys.executable,str(ROOT/'scripts/discover_emtp.py'),'--root',str(root),'--out',str(out)],capture_output=True,text=True)
            self.assertEqual(p.returncode,0,p.stderr)
            obj=json.loads(out.read_text()); self.assertIn(str(root/'emtpopt.exe'),obj['candidates']['executables'])
            self.assertIn(str(root/'sample.py'),obj['candidates']['python_candidates'])

if __name__=='__main__': unittest.main()
