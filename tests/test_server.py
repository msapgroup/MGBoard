import tempfile, unittest
from pathlib import Path
from mgboard import server
class SceneTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.old=server.DB
        server.DB=Path(self.temp.name)/"test.sqlite3"
        self.scene={"id":"test","name":"Corporate Lobby","template":server.templates()[0]["id"],"duration":60,"enabled":True}
    def tearDown(self):
        server.DB=self.old
        self.temp.cleanup()
    def test_catalog(self):
        ts=server.templates()
        self.assertEqual(len(ts),68)
        self.assertEqual(sum(t["category"]=="business" for t in ts),50)
        self.assertEqual(len({t["id"] for t in ts}),68)
    def test_draft_separate_from_live(self):
        server.save("draft",server.validate([self.scene]))
        self.assertEqual(server.read("live",None),None)
        first=server.publish()
        self.scene["name"]="Changed"
        server.save("draft",[self.scene])
        self.assertEqual(server.read("live",None),first)
        self.assertEqual(server.publish()["scenes"][0]["name"],"Changed")
    def test_exclude_preserves_draft(self):
        self.scene["enabled"]=False
        server.save("draft",[self.scene])
        self.assertEqual(server.publish()["scenes"],[])
        self.assertEqual(server.read("draft",[]),[self.scene])
    def test_invalid_duration(self):
        self.scene["duration"]=0
        with self.assertRaises(ValueError): server.validate([self.scene])
    def test_duplicate_ids(self):
        with self.assertRaises(ValueError): server.validate([self.scene,self.scene])
if __name__=="__main__": unittest.main()
