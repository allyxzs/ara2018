import json, os, re, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from hotel_robot.core import analyze, demo, grafico, FIELDS
from hotel_robot.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo(self):
        d=demo(); self.assertEqual(d["summary"]["count"],5); self.assertEqual(d["agent"],"ara2018")
        self.assertTrue(all(0<=r["score"]<=100 for r in d["items"]))
    def test_best_and_average(self):
        d=demo(); self.assertEqual(d["summary"]["best"],max(d["items"],key=lambda r:r["score"])["name"])
    def test_validation(self):
        with self.assertRaises(ValueError): analyze([])
        bad=dict(name="x",**{f[0]:-1 for f in FIELDS})
        with self.assertRaises(ValueError): analyze([bad])
        with self.assertRaises(ValueError): analyze([{"name":"x"}])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico(),grafico())
        with open(os.path.join(ROOT,"assets","grafico.svg"),encoding="utf-8") as fh: self.assertEqual(fh.read(),grafico())
    def test_i18n_same_keys(self):
        m=re.search(r"const I18N=(\{.*?\});const DEMO",PAGE,re.S); self.assertIsNotNone(m)
        d=json.loads(m.group(1)); self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
        self.assertIn("localStorage",PAGE); self.assertIn('data-lang="pt"',PAGE)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,f),encoding="utf-8") as fh: txt=fh.read()
            self.assertIn("README.pt-BR.md",txt); self.assertIn("README.es.md",txt); self.assertIn("demo.gif",txt)
    def test_assets_exist(self):
        for f in ("logo.svg","print.png","demo.gif","grafico.svg"):
            self.assertGreater(os.path.getsize(os.path.join(ROOT,"assets",f)),100)
if __name__=="__main__": unittest.main()
