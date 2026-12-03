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
    def test_restore_keeps_history_and_draft(self):
        server.save("draft",[self.scene])
        original=server.publish()
        self.scene["name"]="New version"
        server.save("draft",[self.scene])
        newer=server.publish()
        restored=server.restore(original["revision"],newer["revision"])
        self.assertEqual(restored["scenes"][0]["name"],"Corporate Lobby")
        self.assertEqual(server.read("draft",[])[0]["name"],"New version")
        self.assertEqual(len(server.history()),3)
        self.assertEqual(server.history()[0]["restored_from"],original["revision"])
        self.assertNotEqual(restored["revision"],original["revision"])
    def test_restore_rejects_stale_or_missing_version(self):
        server.save("draft",[self.scene])
        live=server.publish()
        with self.assertRaises(ValueError): server.restore(live["revision"],"stale")
        with self.assertRaises(ValueError): server.restore("missing",live["revision"])
        self.assertEqual(server.read("live",None),live)
        self.assertEqual(len(server.history()),1)
    def test_history_keeps_excluded_scenes(self):
        self.scene["enabled"]=False
        server.save("draft",[self.scene])
        old=server.publish()
        self.scene["enabled"]=True
        server.save("draft",[self.scene])
        new=server.publish()
        restored=server.restore(old["revision"],new["revision"])
        self.assertEqual(restored["scenes"],[])
        self.assertFalse(server.history()[0]["scenes"][0]["enabled"])
    def test_media_browse_and_traversal(self):
        old=server.MEDIA
        try:
            server.MEDIA=Path(self.temp.name)/"media"
            server.MEDIA.mkdir()
            (server.MEDIA/"photo.jpg").write_bytes(b"image")
            (server.MEDIA/"secret.txt").write_text("secret")
            self.assertEqual([x["name"] for x in server.browse()],["photo.jpg"])
            with self.assertRaises(ValueError):server.media_path("../test.sqlite3")
            with self.assertRaises(ValueError):server.media_path("secret.txt")
        finally:server.MEDIA=old
    def test_byte_ranges(self):
        self.assertEqual(server.byte_range("bytes=2-4",10),(2,4))
        self.assertEqual(server.byte_range("bytes=-3",10),(7,9))
        with self.assertRaises(ValueError):server.byte_range("bytes=10-",10)
    def test_media_binding(self):
        template=next(t for t in server.templates() if t["id"]=="cinema")
        self.scene["template"]=template["id"]
        bid=template["blocks"][0]["id"]
        self.scene["media"]={bid:["videos/demo.mp4"]}
        server.validate([self.scene])
        self.scene["media"]={bid:["../demo.mp4"]}
        with self.assertRaises(ValueError):server.validate([self.scene])
if __name__=="__main__": unittest.main()
