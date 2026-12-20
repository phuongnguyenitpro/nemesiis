import argparse
import csv
import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

SPEC=importlib.util.spec_from_file_location("generator",Path(__file__).resolve().parents[1]/"generators/generate-blocklist.py")
g=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(g)

class GeneratorTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        # Synthetic unit-test data only: public resolvers are NOT malicious IOC.
        self.a=self.root/"candidates"; self.a.write_text("8.8.8.8\n9.9.9.9\n8.8.8.8\n")
        self.master=self.root/"master"
        self.master.write_text("type,value,source\nipv4,8.8.8.8,https://example.invalid/a\nipv4,9.9.9.9,https://example.invalid/b\n")
        self.whitelist=self.root/"whitelist"; self.whitelist.write_text("")
        self.approval=self.root/"approval"
        self.now=datetime(2026,12,20,tzinfo=timezone.utc)
        self.args=argparse.Namespace(mode="review",candidates=self.a,master=self.master,
            approval=None,whitelist=None,priority="P1",target="all",out=self.root/"out")
    def set_approval(self,rows):
        with self.approval.open("w",newline="") as f:
            w=csv.writer(f);w.writerow(g.APPROVAL_HEADER);w.writerows(rows)
        self.args.mode="approved";self.args.approval=self.approval;self.args.whitelist=self.whitelist
    def test_review_all_no_executable_lines(self):
        result=g.generate(self.args,self.now)
        self.assertEqual(result["selected_count"],2)
        self.assertEqual(len(result["files"]),12)
        for filename in result["files"]:
            lines=(self.args.out/filename).read_text().splitlines()
            self.assertTrue(filename.endswith("review-preview.txt"))
            self.assertTrue(all(x.startswith("REVIEW | ") for x in lines[1:]))
        with self.assertRaises(FileExistsError):g.generate(self.args,self.now)
    def test_approved_all(self):
        self.set_approval([["8.8.8.8","P1","2026-12-21T00:00:00Z","test","https://example.invalid/a"]])
        result=g.generate(self.args,self.now)
        self.assertEqual(result["selected_count"],1)
        self.assertEqual(result["valid_until_utc"],"2026-12-21T00:00:00Z")
        self.assertEqual(len({x.split("/")[0] for x in result["files"]}),12)
        self.assertEqual((self.args.out/"watchguard/blocked-sites.txt").read_text(),"8.8.8.8\n")
        self.assertEqual(ET.parse(self.args.out/"sophos/iphost.entity.xml").findtext("ListOfIPAddresses"),"8.8.8.8")
        self.assertEqual(json.loads((self.args.out/"cisco-firepower/hosts.json").read_text())[0]["value"],"8.8.8.8")
        self.assertIn("-Enabled False -WhatIf:",(self.args.out/"windows/stage-disabled.ps1").read_text())
        self.assertNotIn("add rule",(self.args.out/"linux/nftables.nft").read_text())
    def test_expiry_whitelist_priority(self):
        self.set_approval([["8.8.8.8","P1","2026-12-19T00:00:00Z","test","https://example.invalid/a"],
                           ["9.9.9.9","P1","2026-12-22T00:00:00Z","test","https://example.invalid/b"]])
        self.whitelist.write_text("9.9.9.0/24\n")
        with self.assertRaisesRegex(ValueError,"no eligible"):g.generate(self.args,self.now)
        self.assertFalse(self.args.out.exists())
        self.whitelist.write_text("")
        m=g.generate(self.args,self.now)
        self.assertEqual(m["selected_count"],1)
        self.assertEqual(m["excluded"][0]["reason"],"expired")
    def test_reject_unapproved(self):
        self.args.mode="approved"
        with self.assertRaises(ValueError):g.generate(self.args,self.now)
    def test_reject_wrong_source(self):
        self.set_approval([["8.8.8.8","P1","2026-12-21T00:00:00Z","test","https://example.invalid/wrong"]])
        with self.assertRaisesRegex(ValueError,"exact source"):g.generate(self.args,self.now)
    def test_reject_invalid_ip(self):
        for bad in ("127.0.0.1","192.168.1.1","224.0.0.1","::1","8.8.8.8/32","203.0.113.1","8.8.8.8;delete"):
            with self.subTest(bad=bad),self.assertRaises(ValueError):g.ipv4(bad)
    def test_p2_only(self):
        self.set_approval([["8.8.8.8","P2","2026-12-21T00:00:00Z","test","https://example.invalid/a"]])
        self.args.priority="P2"
        self.assertEqual(g.generate(self.args,self.now)["priority"],"P2")
    def test_duplicate_approval(self):
        row=["8.8.8.8","P1","2026-12-21T00:00:00Z","test","https://example.invalid/a"]
        self.set_approval([row,row])
        with self.assertRaisesRegex(ValueError,"duplicate"):g.generate(self.args,self.now)
if __name__=="__main__":
    unittest.main()
