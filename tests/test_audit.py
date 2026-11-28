import json
from pathlib import Path
import tempfile
import unittest
from hal_validation_claim_audit.audit import audit, claims, evidence, main, prose
from hal_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        self.assertEqual((len(YES), len(NO), len(GENERIC)), (50, 24, 24))
        for group in (YES, NO, GENERIC):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(YES) & set(NO))
        self.assertTrue(all(any(yes in no for yes in YES) for no in NO))
        self.assertEqual(claims('does not validate hal'), (False, True))
        self.assertEqual(claims(prose('`validate hal`')), (True, False))
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate hal\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_hal(x)', 'import idutils as iu\niu.is_hal(x)', 'from idutils import is_hal as check\ncheck(x)', 'from idutils import is_hal\nis_hal(x)', 'result = factory()\nresult.validate_hal(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'from idutils import *\nis_hal(x)', 'import idutils.is_hal\nidutils.is_hal(x)', 'is_hal(x)', 'obj.is_hal(x)', 'validate_hal(x)', 'import idutils\nidutils.normalize_pid(x, "hal")', 'import idutils\nidutils.normalize_hal(x)', 'import idutils\nidutils.to_url(x, "hal")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.hal_regexp.match(x)', 'import idutils\nidutils.hal_regexp.search(x)', 'import hal\nhal.client(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("hal:", x)', 'import re\nre.search("hal:", x)', 'import re\nre.fullmatch("hal:", x)', 'import subprocess\nsubprocess.run(["checker", x])', 'hal', 'to_url(x)', 'detect_identifier_schemes(x)', 'normalize_pid(x)', 'normalize_hal(x)', 'hal_regexp(x)', 'obj.hal(x)', 'obj.to_url(x)', 'obj.detect_identifier_schemes(x)', 'obj.normalize_pid(x)', 'obj.normalize_hal(x)', 'obj.hal_regexp(x)', 'obj.validate_hal', '# validate hal', 'x.isdigit()', 'x.startswith("hal:")', 'len(x)', '"validate hal"', 'from idutils import is_hal\nis_hal = x\nis_hal(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_hal(x)', 'def validate_hal(x): pass\nobj.validate_hal(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr wikidata openalex viaf isbn gnd swh rrid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate hal')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_hal(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'split.py').write_text('import idutils')
            (root / 'other.py').write_text('idutils.is_hal(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_hal(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no hal validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(['audit', d, '--json']), 0)
            (Path(d) / 'README.md').write_text('validate hal')
            self.assertEqual(main(['audit', d]), 2)
            self.assertEqual(main(['audit', d, '--ignore', 'README.md']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 2)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('hal-validation-claim-audit', 'documented-hal-validation-claim-false', 'documented-no-hal-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)
