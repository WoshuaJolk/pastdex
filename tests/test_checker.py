import io
import sys
import re
import shlex
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import yaml

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import chart  # noqa: E402
import check_finding as checker  # noqa: E402
import compare  # noqa: E402
import commit_location  # noqa: E402
import location_guard as guard  # noqa: E402

# Made-up values that point at nothing in particular.
LAT, LON = 12.34567, 98.76543


class ComparisonCommandTests(unittest.TestCase):
    ENTRY = "---\nid: a\nviewer: table\nviewer_data:\n  table:\n    columns: [A, B]\nname: B\n---\nBody\n"
    CSV = "test,found,chance,lo,hi\nReal,18,1,15,21\nReversed,-4,,-6,-2\n"
    ARGS = ("--rows", "test", "--value", "found=Found", "--value", "chance=Chance", "--label", "Matches", "--range", "lo", "hi")

    def run_compare(self, table: str, *args: str, entry: str | None = None):
        with tempfile.TemporaryDirectory() as d:
            e, c = Path(d) / "e.md", Path(d) / "d.csv"
            e.write_text(entry or self.ENTRY)
            c.write_text(table)
            with redirect_stdout(io.StringIO()):
                compare.main([str(e), str(c), *args])
                once = e.read_text()
                compare.main([str(e), str(c), *args])
            self.assertEqual(once, e.read_text())
            return yaml.safe_load(once.split("---\n")[1]), Path(d)

    def test_writes_the_chart_and_keeps_the_table(self):
        meta, _ = self.run_compare(self.CSV, *self.ARGS, "--mark", "1", "--line", "0=None")
        made = meta["viewer_data"]["comparison"]
        self.assertEqual(meta["viewer"], "comparison")
        self.assertEqual(meta["viewer_data"]["table"], {"columns": ["A", "B"]})
        self.assertEqual(made["rows"], ["Real", "Reversed"])
        self.assertEqual(made["series"][0], {"label": "Found", "values": [18, -4], "low": [15, -6], "high": [21, -2]})
        self.assertEqual(made["series"][1]["values"], [1, None])
        self.assertEqual(made["line"], {"at": 0, "label": "None"})

    def test_checker_rebuilds_it(self):
        with tempfile.TemporaryDirectory() as d:
            file = "findings/code/a/d.csv"
            (Path(d) / file).parent.mkdir(parents=True)
            (Path(d) / file).write_text(self.CSV)
            meta, _ = self.run_compare(self.CSV, *self.ARGS)
            data = meta["viewer_data"]["comparison"]
            data["made_from"]["file"] = meta["reproduce"]["files"][0]["path"] = file
            with patch.object(checker, "REPO_ROOT", Path(d)):
                self.assertEqual(checker.check_comparison(meta, data), ([], f"every number matches `{file}`"))
                data["series"][0]["values"][0] = 19
                self.assertIn("does not match", checker.check_comparison(meta, data)[0][0])
                self.assertIn("withheld", checker.check_comparison({**meta, "location": "withheld"}, data)[0][0])

    def test_refuses_what_it_cannot_draw(self):
        for table, args in [
            ("test,found\nA,18%\n", ("--rows", "test", "--value", "found", "--label", "x")),
            (self.CSV, (*self.ARGS, "--log")),
            (self.CSV, (*self.ARGS, "--mark", "3")),
            (self.CSV, ("--rows", "nope", "--value", "found", "--label", "x")),
        ]:
            with self.assertRaises(SystemExit):
                self.run_compare(table, *args)
        with self.assertRaises(SystemExit):
            self.run_compare(self.CSV, *self.ARGS, entry=self.ENTRY.replace("id: a", "id: a\nlocation: withheld"))

    def test_advice(self):
        plot = {"viewer": "data-plot", "viewer_data": {"plot": {"x_label": "Group (1=North, 2=South)"}}}
        self.assertIn("stand for names", checker.display_advice(plot))
        plot["viewer_data"]["plot"]["x_label"] = "Hours since onset (0 = 6:15 AM)"
        self.assertIsNone(checker.display_advice(plot))
        table = lambda *c: {"viewer": "table", "viewer_data": {"table": {"rows": [["a", v] for v in c]}}}  # noqa: E731
        self.assertIn("mostly numbers", checker.display_advice(table("58.7%", "1,024", "3")))
        self.assertIsNone(checker.display_advice(table("1259 CE", "a monk", "3 of 4")))


class ChartCommandTests(unittest.TestCase):
    ENTRY = "---\nid: a\nviewer: figure\nviewer_data:\n  highlights:\n    - label: keep\n  plot:\n    old: 1\nname: B\n---\nBody\n"

    def run_chart(self, table: str, *args: str, entry: str | None = None):
        with tempfile.TemporaryDirectory() as d:
            e, c = Path(d) / "e.md", Path(d) / "d.csv"
            e.write_text(entry or self.ENTRY)
            c.write_text(table)
            with redirect_stdout(io.StringIO()) as out:
                chart.main([str(e), str(c), *args])
                once = e.read_text()
                chart.main([str(e), str(c), *args])
            self.assertEqual(once, e.read_text())
            return yaml.safe_load(once.split("---\n")[1]), once, out.getvalue()

    def test_writes_chart_and_keeps_the_rest(self):
        meta, text, _ = self.run_chart("t,v,s\n1,2.5,0.1\n2,,0.1\n3,4,0.2\n", "--x", "t=Year", "--y", "v=Depth (m)", "--err", "s")
        self.assertEqual(meta["viewer"], "data-plot")
        self.assertEqual(meta["viewer_data"]["highlights"], [{"label": "keep"}])
        self.assertEqual(meta["viewer_data"]["plot"]["x_label"], "Year")
        self.assertEqual(meta["viewer_data"]["plot"]["series"][0]["points"], [[1, 2.5, 0.1], [3, 4, 0.2]])
        self.assertNotIn("old", meta["viewer_data"]["plot"])
        self.assertEqual(meta["name"], "B")
        self.assertTrue(text.endswith("---\nBody\n"))

    def test_groups_lines_and_empty_viewer_data(self):
        meta, _, _ = self.run_chart("t,v,g\n1,2,b\n2,3,c\n3,4,b\n", "--x", "t", "--y", "v", "--by", "g", entry="---\nid: a\nviewer_data: {}\n---\n")
        self.assertEqual([s["label"] for s in meta["viewer_data"]["plot"]["series"]], ["b", "c"])
        meta, _, _ = self.run_chart("t,v,m\n2,3,9\n1,2,8\n", "--x", "t", "--y", "v", "--line", "m=Model")
        self.assertEqual(meta["viewer_data"]["plot"]["series"][1], {"label": "Model", "style": "line", "points": [[1, 8], [2, 9]]})

    def test_lines_keep_only_the_points_that_shape_them(self):
        rows = "".join(f"{i},{i if i < 50 else 50}\n" for i in range(101))
        meta, _, _ = self.run_chart("t,v\n" + rows, "--x", "t", "--line", "v")
        self.assertEqual(meta["viewer_data"]["plot"]["series"][0]["points"], [[0, 0], [50, 50], [100, 50]])

    def linked(self, d, head="reproduce:\n  files: []\n"):
        """An entry with a chart made by the real command."""
        root = Path(d)
        (root / "findings").mkdir()
        entry = root / "findings" / "a.md"
        entry.write_text("---\nid: a\n" + head + "name: B\n---\n")
        (root / "d.csv").write_text("t,v,m\n1,2.5,1\n2,4,2\n3,7,3\n")
        with redirect_stdout(io.StringIO()):
            chart.main([str(entry), str(root / "d.csv"), "--x", "t", "--y", "v", "--line", "m"])
        return root, entry

    def problems(self, root, entry, change=lambda meta: None):
        meta = yaml.safe_load(entry.read_text().split("---\n")[1])
        change(meta)
        with patch.object(checker, "REPO_ROOT", root):
            return checker.check_chart_source(meta, meta["viewer_data"]["plot"])

    def test_chart_is_rebuilt_from_its_attached_file(self):
        with tempfile.TemporaryDirectory() as d:
            root, entry = self.linked(d)
            errs, note = self.problems(root, entry)
            self.assertEqual(errs, [])
            self.assertIn("every point matches", note)
            plot = lambda m: m["viewer_data"]["plot"]
            for change, words in (
                (lambda m: plot(m)["series"][0]["points"][1].__setitem__(1, 5), "does not match"),
                (lambda m: plot(m)["series"][0]["points"].pop(), "does not match"),
                (lambda m: plot(m)["series"].pop(), "does not match"),
                (lambda m: plot(m)["made_from"].__setitem__("x", "nope"), "cannot be rebuilt"),
                (lambda m: plot(m)["made_from"].__setitem__("file", "findings/code/a/../b/d.csv"), "must be a CSV"),
                (lambda m: m.pop("reproduce"), "reproduce.files"),
            ):
                errs, _ = self.problems(root, entry, change)
                self.assertTrue(errs and words in errs[0], (words, errs))
            relabel = lambda m: plot(m)["series"][0].__setitem__("label", "Better words")
            self.assertEqual(self.problems(root, entry, relabel)[0], [])
            (root / "findings/code/a/d.csv").write_text("t,v,m\n1,2.5,1\n2,9,2\n3,7,3\n")
            self.assertIn("does not match", self.problems(root, entry)[0][0])
            (root / "findings/code/a/d.csv").unlink()
            self.assertIn("missing", self.problems(root, entry)[0][0])

    def test_chart_without_a_file_is_only_noted(self):
        self.assertEqual(checker.check_chart_source({"id": "a"}, {"series": []})[0], [])
        self.assertIn("not linked", checker.check_chart_source({"id": "a"}, {"series": []})[1])

    def test_file_is_listed_in_every_layout(self):
        for head in ("", "reproduce:\n  command: null # x\n  files: []\n  #  - path: c.py\n  repo: null\n", "reproduce:\n  files:\n    - path: c.py\n      label: Code\n  repo: null\n", "reproduce:\n  files:\n  - path: c.py\n    label: Code\n"):
            with tempfile.TemporaryDirectory() as d:
                root, entry = self.linked(d, head)
                meta = yaml.safe_load(entry.read_text().split("---\n")[1])
                self.assertEqual([f["path"] for f in meta["reproduce"]["files"]], ["findings/code/a/d.csv"] + (["c.py"] if "Code" in head else []))
                self.assertEqual(self.problems(root, entry)[0], [])

    def test_withheld_find_keeps_its_file_private(self):
        with tempfile.TemporaryDirectory() as d:
            root, entry = self.linked(d, "location: withheld\n")
            self.assertNotIn("made_from", entry.read_text())
            self.assertFalse((root / "findings/code").exists())

    def guide(self):
        return next(Path(checker.REPO_ROOT).glob("report-*-discovery.md")).read_text(encoding="utf-8")

    def test_the_guides_own_chart_example_works(self):
        text = self.guide().split("#### A. A chart")[1]
        data = re.search(r"```csv\n(.*?)```", text, re.S)[1]
        command = shlex.split(re.search(r"```bash\npython3 scripts/chart.py (.*?)\n```", text, re.S)[1])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "findings").mkdir()
            entry = root / "findings" / "a.md"
            entry.write_text("---\nid: a\nviewer: figure\n---\n")
            (root / "data.csv").write_text(data)
            with redirect_stdout(io.StringIO()):
                chart.main([str(entry), str(root / "data.csv"), *command[2:]])
            self.assertEqual(self.problems(root, entry)[0], [])

    def test_the_guides_own_examples_are_valid(self):
        text = self.guide().split("### Make the graphic")[1].split("#### Check the graphic")[0]
        shown = set()
        for block in re.findall(r"```yaml\n(.*?)```", text, re.S):
            meta = yaml.safe_load(block)
            data = meta.get("viewer_data") or {}
            shown.add(meta.get("viewer"))
            for field, x, y in (("earth_map", "lon", "lat"), ("sky_map", "ra", "dec")):
                if field in data:
                    self.assertEqual(checker.check_map(data[field], x, y), [])
        for viewer in shown - {None}:
            self.assertIn(viewer, getattr(checker, "VALID_VIEWERS", None) or checker.VIEWER_REQUIRED_FIELDS)

    def test_map_with_other_field_names_is_rejected(self):
        self.assertIn("spelled that way", checker.check_map({"points": [{"ra_deg": 1, "dec_deg": 2}]}, "ra", "dec")[0])
        self.assertTrue(checker.check_map({"footprints": [{"lat_min": 1}]}, "lon", "lat"))
        self.assertTrue(checker.check_map({}, "lon", "lat"))
        self.assertTrue(checker.check_map(None, "lon", "lat"))

    def test_new_charts_need_a_file(self):
        plot = {"series": []}
        for date, wrong in (("2026-12-31", False), ("2027-01-01", True), (None, False), ("YYYY-MM-DD", False)):
            self.assertEqual(bool(checker.check_chart_source({"id": "a", "known_check": {"date": date}}, plot)[0]), wrong, date)
        self.assertTrue(checker.check_chart_source({"id": "a", "parent": "p", "date": "2027-02-01"}, plot)[0])
        self.assertEqual(checker.check_chart_source({"id": "a", "known_check": {"date": "2027-02-01"}}, plot, hidden=True)[0], [])

    def test_chart_on_a_follow_up(self):
        for place, linked in (("public", True), ("withheld", False)):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                (root / "findings/followups/p").mkdir(parents=True)
                (root / "findings/p.md").write_text(f"---\nid: p\nlocation: {place}\n---\n")
                entry = root / "findings/followups/p/s.md"
                entry.write_text("---\nparent: p\nid: s\n---\n")
                (root / "d.csv").write_text("t,v\n1,2\n2,4\n")
                with redirect_stdout(io.StringIO()):
                    chart.main([str(entry), str(root / "d.csv"), "--x", "t", "--y", "v"])
                self.assertNotIn("viewer:", entry.read_text())
                self.assertEqual((root / "findings/followups/p/code/s/d.csv").is_file(), linked)
                self.assertEqual("made_from" in entry.read_text(), linked)
                if linked:
                    self.assertEqual(self.problems(root, entry)[0], [])

    def test_says_when_it_thins_or_drops(self):
        meta, _, out = self.run_chart("t,v\n" + "".join(f"{i},{i % 7}\n" for i in range(4000)), "--x", "t", "--y", "v")
        self.assertEqual(len(meta["viewer_data"]["plot"]["series"][0]["points"]), 1500)
        self.assertIn("1500 of 4000", out)

    def test_wrong_column_names_the_real_ones(self):
        with self.assertRaises(SystemExit) as e:
            self.run_chart("t,v\n1,2\n", "--x", "time", "--y", "v")
        self.assertIn("t, v", str(e.exception))


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.findings = self.root / "findings"
        self.findings.mkdir()
        self.enterContext(patch.multiple(checker, REPO_ROOT=self.root, FINDINGS_DIR=self.findings))

    def write(self, slug, body="", **fields):
        path = self.findings / f"{slug}.md"
        meta = dict(id=slug, kind="re-dating", discoverer="@demo", claim="Test", short_description="Test",
                    categories=["documents"], topic="lives", subjects=["Inscriptions"], location="public", coords=dict(lat_deg=LAT, lon_deg=LON),
                    provenance="documented", provenance_note="In a city museum since 1911, from a recorded excavation",
                    human_remains=False, exposes_living_people=False)
        meta.update(fields)
        path.write_text("---\n" + yaml.safe_dump(meta) + "---\n" + body)
        return path

    def withheld(self, slug="hidden", body="", **fields):
        base = dict(kind="archaeological-site", location="withheld", coords=None, region="Southeast Asia",
                    reported_to="National heritage office, 2026-12-01")
        base.update(fields)
        return self.write(slug, body, **base)

    def attach(self, name, data, slug="hidden", folder="code"):
        path = self.findings / folder / slug / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())
        return path

    def check(self, *paths, online=False):
        output = io.StringIO()
        argv = ["check", *([] if online else ["--offline"]), *map(str, paths)]
        with patch.object(sys, "argv", argv), redirect_stdout(output):
            result = checker.main()
        return result, output.getvalue()

    def assertPasses(self, *paths):
        result, out = self.check(*paths)
        self.assertEqual(result, 0, out)

    def assertFails(self, text, *paths):
        result, out = self.check(*paths)
        self.assertEqual(result, 1, out)
        self.assertIn(text, out)
        return out

    def test_valid_entries_pass(self):
        self.write("crater")
        self.withheld()
        self.assertPasses()

    def test_public_needs_valid_coordinates(self):
        for coords in (None, dict(lat_deg=LAT), dict(lat_deg=91, lon_deg=0), dict(lat_deg=0, lon_deg=181)):
            self.write("crater", coords=coords)
            self.assertEqual(self.check()[0], 1, coords)

    def test_location_must_be_declared(self):
        self.write("crater", location=None)
        self.assertFails("`location` must be")

    def test_sensitive_finds_cannot_be_public(self):
        for kind in ("archaeological-site", "fossil_site", "shipwreck", "cave-system", "coin-hoard", "battlefield", "lost-town"):
            self.write("find", kind=kind)
            self.assertFails("requires `location: withheld`")
        self.write("find", claim="A Roman villa and burials beside the crater")
        self.assertFails("location_reason")
        self.write("find", claim="A Roman villa and burials beside the crater", location_reason="Published in 1950")
        self.assertPasses()

    def test_withheld_rules(self):
        for fields, text in [
            (dict(coords=dict(lat_deg=LAT, lon_deg=LON)), "`coords` must be empty"),
            (dict(region=None), "`region` is required"),
            (dict(reported_to="not yet"), "`reported_to` must name"),
            (dict(viewer="earth-map", viewer_data=dict(earth_map={})), "earth-map"),
            (dict(viewer="satellite-cutout"), "use `viewer: sketch`"),
            (dict(viewer="sketch"), "requires field(s): sketch"),
            (dict(images=dict(cutout="https://example.org/a")), "cannot use pictures"),
            (dict(sketch=dict(shape="blob", size_m=70, height_m=0.5, setting="forest")), "`sketch.shape`"),
            (dict(sketch=dict(shape="ring", size_m=67, height_m=0.5, setting="forest")), "must be rounded"),
            (dict(sketch=dict(shape="ring", size_m=70, height_m=0.5, setting="forest", note="x")), "exactly"),
            (dict(evidence_commitment=["abc"]), "evidence_commitment"),
            (dict(country="Atlantis"), "`country` must be"),
            (dict(country=["Brazil"]), "`country` must be"),
            (dict(viewer="data-plot", viewer_data=dict(plot=dict(series=[dict(label="a", points=[[i, i / 7] for i in range(30)])]))), "too detailed"),
            (dict(viewer="data-plot", viewer_data=dict(plot=dict(series=[dict(label="a", points=[[0, 0.03], [7.3, 1.27], [20, 2.11]])]))), "too precise"),
            (dict(location_commitment="abc"), "location_commitment"),
        ]:
            self.withheld(**fields)
            self.assertFails(text)

    def test_a_safe_withheld_find_passes(self):
        self.withheld(viewer="sketch", country="Brazil", evidence_commitment=["a" * 64], sketch=dict(shape="ring", size_m=70, height_m=0.5, setting="forest"))
        self.assertPasses()
        self.write("open", sketch=dict(shape="ring", size_m=70, height_m=0.5, setting="forest"))
        self.assertFails("only for `location: withheld`")
        self.write("open", country="Brazil")
        self.assertFails("`country` is only for")

    def test_leaks_in_every_file_and_never_echoed(self):
        leak = f"{LAT}, {LON}"
        for make in (
            lambda: self.withheld(body=f"\nIt is at {leak}.\n"),
            lambda: self.withheld(region=leak),
            lambda: self.attach("run.py", f"site = ({leak})\n"),
            lambda: self.attach("notes.txt", leak, folder="followups"),
            lambda: self.attach(f"{LAT}_{LON} {leak}.txt", "x"),
        ):
            self.withheld()
            extra = make()
            out = self.assertFails("Hard failures", self.findings / "hidden.md")
            self.assertNotIn(str(LAT), out)
            self.assertNotIn(str(LON), out)
            if extra.suffix != ".md":
                extra.unlink()
        self.withheld()
        self.assertPasses()

    def test_yaml_error_does_not_echo_the_file(self):
        path = self.withheld()
        path.write_text(f"---\nid: hidden\nnote: [{LAT} {LON}: : {{\n---\n")
        self.assertNotIn(str(LAT), self.assertFails("invalid YAML"))

    def test_attachment_without_a_page_counts_as_withheld(self):
        self.assertFails("looks like", self.attach("run.py", f"lat = {LAT}\n", slug="unknown"))

    def test_attachments_of_withheld_findings(self):
        self.withheld()
        for name, data, ok in [
            ("map.kml", "<kml/>", False), ("plan.svg", "<svg/>", False), ("t.csv", "id,Latitude\n1,\n", False),
            ("t.csv", "distance_m,height_m\n1.25,2.50\n", False), ("a.webp", b"RIFF....WEBPVP8 data", False), ("run.py", "print(1)\n", True),
            ("a.webp", b"RIFF....WEBPVP8X....EXIFdata", False), ("a.jpg", b"\xff\xd8\xff\xe1..Exif\x00\x00", False),
        ]:
            path = self.attach(name, data)
            self.assertEqual(self.check(path)[0], 0 if ok else 1, name)
            path.unlink()

    def test_public_findings_may_attach_coordinates(self):
        self.write("crater")
        self.assertPasses(self.attach("points.csv", f"lat,lon\n{LAT},{LON}\n", slug="crater"))

    def test_no_lookups_for_withheld_or_misfiled_findings(self):
        self.withheld()
        self.write("wrong", kind="tomb")
        with patch.object(checker, "http_get_text") as get:
            self.check(online=True)
        get.assert_not_called()

    def test_lookup_failure_is_not_a_clear_result(self):
        path = self.write("crater", identifiers=["Demo"])
        with patch.object(checker, "http_get_text", side_effect=TimeoutError("slow")):
            result, out = self.check(path, online=True)
        self.assertEqual(result, 0)
        self.assertEqual(out.count("UNAVAILABLE"), 4)

    def test_duplicates(self):
        self.write("one", identifiers=["Demo 1"])
        self.write("two", identifiers=["demo 1"], coords=dict(lat_deg=LAT + 0.001, lon_deg=LON))
        result, out = self.check()
        self.assertEqual(result, 0)
        self.assertEqual(out.count("shared identifier"), 2)
        self.assertEqual(out.count("111 m from"), 2)

    def test_id_matches_filename(self):
        self.write("one", id="two")
        self.assertFails("must match the filename")

    def test_categories_and_status(self):
        for fields in (dict(categories=[]), dict(categories=["psychic"]), dict(categories="documents"),
                       dict(status="certain"), dict(status="expert-reviewed"), dict(observed_dates=["June"])):
            self.write("crater", **fields)
            self.assertEqual(self.check()[0], 1, fields)
        self.write("crater", categories=["documents", "handwriting"], status="expert-reviewed", vouched_by="A. Demo, epigrapher",
                   observed_dates=["2025-06-01"])
        self.assertPasses()

    def test_topic_and_subjects(self):
        for fields, text in [
            (dict(topic=None), "`topic` must be"), (dict(topic="satellite"), "`topic` must be"),
            (dict(topic=["lives"]), "`topic` must be"), (dict(topic="archaeology"), "`topic` must be"),
            (dict(subjects=None), "`subjects` must list"), (dict(subjects=[]), "`subjects` must list"),
            (dict(subjects=["Ostraka"] * 6), "`subjects` must list"), (dict(subjects=["Ostraka", "Ostraka"]), "twice"),
            (dict(subjects=["ostraca"]), "Use `Ostraka`"),
            (dict(subjects=["Akkadian"]), "`Akkadian (culture or style)` or `Akkadian (language)`"),
            (dict(subjects=["Unicorn sightings"]), "closest one"),
        ]:
            self.write("crater", **fields)
            self.assertFails(text)

        self.write("crater", subjects=["Old Babylonian", "Cuneiform", "Tablets (information artifacts)"])
        self.assertPasses()

    def test_subject_list_is_complete(self):
        terms = checker.SUBJECT_TERMS
        self.assertGreater(len(terms), 15000)
        self.assertEqual(len({row[0].casefold() for row in terms.values()}), len(terms))
        for row in terms.values():
            self.assertTrue(all(b in terms for b in row[1]), row)

    GAP = dict(provenance="gap", provenance_note="Nothing is recorded about it before 1998")

    def test_history_questions_must_be_answered(self):
        for fields, text in [
            (dict(provenance=None), "`provenance` must be"), (dict(provenance="fine"), "`provenance` must be"),
            (dict(provenance=["gap"]), "`provenance` must be"),
            (dict(provenance_note=None), "who holds the object"), (dict(provenance_note="unknown"), "who holds the object"),
            (dict(provenance="gap", provenance_note=""), "what is missing"),
            (dict(provenance="no-object", provenance_note=""), "why there is no object"),
            (dict(human_remains=None), "`human_remains` must be"), (dict(human_remains="no idea"), "`human_remains` must be"),
            (dict(human_remains=True), "needs `community_contact`"),
            (dict(human_remains=True, community_contact="We asked the national museum"), "needs `community_contact`"),
            (dict(claim="Ancient DNA shows a match"), "mentions human remains"),
            (dict(subjects=["Human remains"]) if "Human remains" in checker.SUBJECT_NAMES else dict(kind="mummy"), "human remains"),
            (dict(exposes_living_people=None), "must be `false`"), (dict(exposes_living_people=True), "must be `false`"),
            (dict(exposes_living_people="false"), "must be `false`"),
            (dict(topic="language"), "`tested_on` must name"), (dict(topic="language", tested_on="yes"), "`tested_on` must name"),
            (dict(claim="A decipherment of the disc"), "`tested_on` must name"),
            (dict(kind="sign-value"), "`tested_on` must name"),
        ]:
            self.write("crater", **fields)
            self.assertFails(text)

    def test_answered_history_questions_pass(self):
        for fields in [
            dict(provenance="no-object", provenance_note="The word is known only from printed glossaries"),
            self.GAP,
            dict(human_remains=True, community_contact="National heritage office agreed, 2026-12-01"),
            dict(claim="Text on a mummy label", human_remains_note="The claim is only about the wooden label",
                 location_reason="The label is in the museum"),
            dict(claim="An oracle bone with a new date"),
            dict(topic="language", tested_on="12 tablets kept aside, 7 of them explained"),
            dict(topic="language", tested_on="No reading claimed, only counts of signs"),
        ]:
            self.write("crater", **fields)
            self.assertPasses()

    def test_no_pictures_of_gaps_or_remains(self):
        remains = dict(human_remains=True, community_contact="National heritage office agreed, 2026-12-01")
        for base in (self.GAP, remains):
            for fields, body in [
                (dict(images=dict(figure="https://example.org/a")), ""), (dict(viewer="figure"), ""),
                (dict(viewer_data=dict(before_image="x")), ""),
                ({}, "![Front](https://example.org/a)"), ({}, "See https://example.org/photo.jpg"), ({}, "<img src=x>"),
            ]:
                self.write("crater", body, **{**base, **fields})
                self.assertFails("picture")
            page = self.write("crater", **base)
            photo = self.attach("photo.webp", b"RIFF", slug="crater", folder="assets")
            self.assertFails("pictures cannot be attached", photo)
            self.assertFails("pictures cannot be attached", page)
            photo.unlink()
            self.assertPasses()
        self.write("crater", "![Front](https://example.org/a)")
        self.assertPasses()

    def test_highlights_on_a_picture(self):
        self.attach("figure.webp", b"RIFF", slug="crater", folder="assets")
        base = dict(viewer="figure", images=dict(figure="findings/assets/crater/figure.webp"))
        entry = lambda *boxes, label="Same name": dict(**base, viewer_data=dict(highlights=[dict(label=label, boxes=list(boxes))]))
        self.write("crater", **entry([0, 0, 50, 12.5], [60, 40, 40, 60]))
        self.assertPasses()
        self.write("crater", **base, viewer_data=dict(highlights=[dict(label="a", boxes=[[1, 1, 5, 5]], note="Why", doubtful=True)]))
        self.assertPasses()
        for fields, text in [
            (dict(viewer="figure", viewer_data=dict(highlights=[dict(label="a", boxes=[[1, 1, 5, 5]])])), "needs `viewer: figure` and a picture"),
            (dict(**base, viewer_data=dict(highlights=[])), "must be a list of 1 to"), (dict(**base, viewer_data=dict(highlights="a")), "must be a list of 1 to"),
            (dict(**base, viewer_data=dict(highlights=["a"])), "needs a `label`"), (entry([1, 1, 5, 5], label=" "), "needs a `label`"),
            (entry(), "needs `boxes`"), (entry([1, 1, 5]), "four numbers"), (entry([1, 1, "5", 5]), "four numbers"),
            (entry([1, 1, float("nan"), 5]), "four numbers"), (entry([1, 1, True, 5]), "four numbers"),
            (entry([60, 1, 50, 5]), "outside the picture"), (entry([-1, 1, 5, 5]), "outside the picture"), (entry([1, 1, 0, 5]), "outside the picture"),
            (entry([0.1, 0.2, 0.3, 0.05]), "not fractions"),
            *((dict(**base, viewer_data=dict(highlights=[{"label": "a", "boxes": [[1, 1, 5, 5]], **more}])), text) for more, text in [
                (dict(note=3), "`note` is text"), (dict(note="x" * 301), "`note` is text"), (dict(doubtful="yes"), "`doubtful` is"), (dict(colour="red"), "unknown field(s) colour")]),
        ]:
            self.write("crater", **fields)
            self.assertFails(text)

    def test_tables(self):
        good = dict(columns=["Form", "Date"], rows=[["kanna", "about 1200 BCE"], ["canna", 50]], mark=[2], caption="From two dictionaries")
        self.write("crater", viewer="table", viewer_data=dict(table=good))
        self.assertPasses()
        for change, text in [(dict(columns=["Form"]), "2 to 5 names"), (dict(columns=["", "Date"]), "2 to 5 names"), (dict(rows=[]), "1 to 30 rows"),
                             (dict(rows=[["a"]], mark=[]), "row 1 needs 2 cells"), (dict(rows=[["a", None]], mark=[]), "row 1 needs 2 cells"),
                             (dict(mark=[3]), "counted from 1"), (dict(mark=[True]), "counted from 1"), (dict(caption=5), "`viewer_data.table.caption`"), (dict(title="x"), "can have `mark`")]:
            self.write("crater", viewer="table", viewer_data=dict(table={**good, **change}))
            self.assertFails(text)
        self.write("crater", viewer="data-plot", viewer_data=dict(table=good))
        self.assertFails("needs `viewer: table`")
        self.write("crater", viewer="table", viewer_data=dict(table=good), location="withheld", region="Demo region", coords=None)
        self.assertFails("cannot be used for a withheld find")

    def test_a_larger_copy_for_zooming(self):
        self.attach("figure.webp", b"RIFF", slug="crater", folder="assets")
        large = self.attach("figure-large.webp", b"x" * 400 * 1024, slug="crater", folder="assets")
        self.attach("big.webp", b"x", slug="crater", folder="assets")
        folder = "findings/assets/crater/"
        marks = dict(highlights=[dict(label="Same name", boxes=[[1, 1, 5, 5]])])
        entry = lambda name, vdata=marks: dict(viewer="figure", images=dict(figure=f"{folder}figure.webp", figure_large=folder + name), viewer_data=vdata)
        page = self.write("crater", **entry("figure-large.webp"))
        self.assertPasses()
        self.assertEqual(checker.check_hygiene([large]), [])
        for fields, text in [(entry("figure-large.webp", {}), "only used with"), (entry("big.webp"), "must end in"), (entry("no-large.webp"), "not found"),
                             ({**entry("figure-large.webp"), **self.GAP}, "picture")]:
            self.write("crater", **fields)
            self.assertFails(text, page)
        large.write_bytes(b"x" * 501 * 1024)
        self.write("crater", **entry("figure-large.webp"))
        self.assertFails("exceeds 500 KB", page)
        self.assertIn("500 KB limit", checker.check_hygiene([large])[0])

    def test_several_pictures_with_linked_text(self):
        folder = "findings/assets/crater/"
        for name in ("front.webp", "back.webp", "front-large.webp"):
            self.attach(name, b"RIFF", slug="crater", folder="assets")
        front, back = dict(label="Front", detail="BM 12345", src=folder + "front.webp", large=folder + "front-large.webp"), dict(label="Back", src=folder + "back.webp")
        mark = dict(label="Line 1", boxes={"Front": [[1, 1, 5, 5]], "Back": [[2, 2, 5, 5]]}, text="שלום", translation="Peace")

        def entry(figures=(front, back), credit="Read and translated by A. Scholar", images=None, **more):
            return dict(viewer="figure", images=images or dict(figures=list(figures)), viewer_data=dict(highlights=[{**mark, **more}], text_credit=credit))
        page = self.write("crater", **entry())
        self.assertPasses()
        one = dict(figure=folder + "front.webp")
        for fields, text in [
            (entry(figures=[front]), "list of 2 to"), (entry(figures=[front, dict(back, label="Front")]), "different `label`"),
            (entry(figures=[front, dict(src=folder + "back.webp")]), "needs a `label`"), (entry(figures=[front, dict(label="Back")]), "needs `label` and `src`"), (entry(figures=[front, dict(back, detail="x" * 61)]), "`detail` is text"),
            (entry(figures=[front, dict(back, src=folder + "gone.webp")]), "not found"), (entry(figures=[front, dict(back, large=folder + "back.webp")]), "must end in"),
            (entry(images=dict(figures=[front, back], **one)), "not both"), (entry(boxes=[[1, 1, 5, 5]]), "says which one"),
            (entry(boxes={"Side": [[1, 1, 5, 5]]}), "no picture is labelled Side"), (entry(boxes={"Front": [[90, 1, 50, 5]]}), "outside the picture"),
            (entry(images=one), "needs `boxes`"), (entry(credit=None), "`viewer_data.text_credit` must say"), (entry(text=5), "`text` is text"),
            ({**entry(), **self.GAP}, "picture"),
        ]:
            self.write("crater", **fields)
            self.assertFails(text, page)

    def test_gaps_hide_the_owner_and_the_sale(self):
        self.write("crater", **self.GAP, identifiers=["Museum 123"])
        self.assertFails("`identifiers` must be empty")
        for secret in ("Sold at auction in 2004", "It was lot 212", "Asking price unknown", "It cost $5,000", "Listed on eBay"):
            self.write("crater", secret, **self.GAP)
            result, out = self.check()
            self.assertEqual(result, 1)
            self.assertIn("looks like sale details", out)
            self.assertNotIn(secret, out)
        page = self.write("crater", "A lot of signs. The price of grain is on line 4.", **self.GAP)
        self.assertPasses()
        self.attach("notes.txt", "Sold at auction", slug="crater")
        self.assertFails("looks like sale details", page)
        self.write("crater", "Bought at auction by the museum in 1911")
        self.assertPasses()

    def test_followups_follow_the_same_rules(self):
        self.write("crater", **self.GAP)
        folder = self.findings / "followups" / "crater"
        folder.mkdir(parents=True)
        meta = dict(parent="crater", id="again", title="A second look at it", kind="follow-up", author="Demo (@demo)",
                    date="2026-12-20", summary="Checked the signs again on all twelve lines and found the same count.", exposes_living_people=False)
        def followup(body="", **fields):
            (folder / "again.md").write_text("---\n" + yaml.safe_dump({**meta, **fields}) + "---\n" + body)
            return folder / "again.md"
        self.assertPasses(followup())
        self.assertFails("cannot show or link to a picture", followup("![Front](https://example.org/a)"))
        self.assertFails("looks like sale details", followup("It was sold at auction"))
        self.assertFails("`exposes_living_people` must be `false`", followup(exposes_living_people=None))

    def test_location_none(self):
        base = dict(kind="word-origin", topic="language", tested_on="40 words kept aside, 31 of them explained", location="none", coords=None)
        self.write("word", **base)
        self.assertPasses()
        for fields, text in [
            (dict(coords=dict(lat_deg=LAT, lon_deg=LON)), "`coords` must be empty"),
            (dict(viewer="earth-map", viewer_data=dict(earth_map=dict(points=[]))), "a map cannot be used"),
            (dict(kind="tomb"), "requires `location: withheld`"),
            (dict(claim="The text comes from a tomb"), "location_reason"),
            (dict(short_description=f"Found at {LAT}, {LON}"), "looks like"),
        ]:
            self.write("word", **{**base, **fields})
            self.assertFails(text)
        self.write("word", **{**base, "claim": "The text comes from a tomb", "location_reason": "On display since 1890"})
        with patch.object(checker, "http_get_text") as get:
            self.assertEqual(self.check(online=True)[0], 0)
        get.assert_not_called()

    def test_published_papers_are_looked_up_without_a_place(self):
        base = dict(kind="fragment-join", topic="ideas", location="none", coords=None, identifiers=["Demo 1"])
        reply = '{"meta": {"count": 1}, "results": [{"title": "Demo tablets", "publication_year": 1950}]}'
        path = self.write("join", **base)
        with patch.object(checker, "http_get_text", return_value=reply) as get:
            result, out = self.check(path, online=True)
        self.assertEqual(result, 0, out)
        self.assertEqual(get.call_count, 1)
        self.assertTrue(get.call_args.args[0].startswith("https://api.openalex.org/"))
        self.assertIn("Demo tablets (1950)", out)

    def test_nothing_is_looked_up_if_the_place_may_need_protecting(self):
        base = dict(topic="ideas", location="none", coords=None, identifiers=["Demo 1"])
        for path in (self.withheld(identifiers=["Demo 1"]), self.write("tomb", **base, kind="tomb"),
                     self.write("leak", **base, kind="new-reading", body=f"\nFound at {LAT}, {LON}.\n")):
            with patch.object(checker, "http_get_text") as get:
                self.check(path, online=True)
            get.assert_not_called()

    def test_plot_rows(self):
        for points, expected in [([[1, 2], [2, 3, 0.4]], 0), (["nonsense"], 1), ([[1, float("nan")]], 1)]:
            self.write("crater", viewer="graph", plot={"series": [{"label": "Demo", "points": points}]})
            self.assertEqual(self.check()[0], expected)


class GuardTests(unittest.TestCase):
    def test_location_formats(self):
        for text in (
            "12.34567, 98.76543", "12.34567, 98.76543.", "(12.34567,98.76543)", "98.76543 12.34567", "- 12.34567\n- 98.76543", "lat: 12.3", '"longitude": 98.7',
            "latitude of 12", "12°20'44\"N", "12.3 N, 98.8 E", "N12.3 E98.8", "47P 654321 1234567", "47PQK 12345 67890",
            "POINT(98 12)", "7P52QQW8+7X", "///one.two.three", "https://www.google.com/maps/@12,98,15z",
            "https://maps.app.goo.gl/abc", "tile T47PQK", "LC08_L2SP_130050_20250101", "path 130 row 50",
            "bbox=98,12,99,13",
        ):
            self.assertTrue(guard.scan_text(text), text)

    def test_ordinary_text(self):
        for text in (
            "The bank is 40.25 m long and 0.5 m high, sampled on 2025-06-01.", "RMSE 0.045, p = 0.003",
            "- [0.0, 100.0]\n- [1.25, 101.5]", "a 12 km wide platform", "slope of 12.5 degrees", "lidar at 1 m, version 2.1.0",
            "https://www.openstreetmap.org/copyright", "lat_deg: null", "0.5 nT and 3 ms",
        ):
            self.assertEqual(guard.scan_text(text), [], text)

    def test_templates_are_clean(self):
        for path in (SCRIPTS.parent / "findings").rglob("_template.md"):
            self.assertEqual(guard.scan_text(path.read_text()), [], path)


class CommitmentTests(unittest.TestCase):
    def test_commitment(self):
        made = commitment = commit_location.commitment(LAT, LON, "secret")
        self.assertRegex(made, checker.COMMITMENT_RE)
        self.assertEqual(commitment, commit_location.commitment(LAT + 1e-9, LON, " secret\n"))
        self.assertNotEqual(made, commit_location.commitment(LAT, LON, "other"))
        with self.assertRaises(ValueError):
            commit_location.commitment(91, 0, "secret")
