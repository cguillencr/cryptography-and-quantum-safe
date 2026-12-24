import unittest, sys, tempfile, subprocess, json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'.bob/skills/quantum-safe-discovery/scripts'))
import assessment as m

class TestLab(unittest.TestCase):
    def setUp(self):
        self.s=m.fresh('demo',True)

    def test_evidence(self):
        self.s['uses'][0]['answers'][0]['source_ref']=''
        with self.assertRaises(ValueError):
            m.validate(self.s,'demo')

    def test_catalog(self):
        item=m.CAT.pop()
        try:
            with self.assertRaises(ValueError):
                m.validate(self.s,'demo')
        finally:
            m.CAT.append(item)

    def test_metrics(self):
        self.assertEqual(m.ratio(2,3),'2/3 (66.7 %)')
        self.assertEqual(m.ratio(4,8),'4/8 (50.0 %)')
        self.assertIn('N/A',m.report(m.fresh('x',False))[0])

    def test_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(2):
                m.export(self.s,Path(tmp))
                for f in (root/'tools-evaluations/consulting-automation/expected').glob('*'):
                    if f.suffix!='.json':
                        self.assertEqual(f.read_text(),(Path(tmp)/f.name).read_text())
        self.assertEqual(m.cell(' =1'),"' =1")

    def test_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            def run(cmd,key='x',data=None):
                return subprocess.run([sys.executable,m.__file__,cmd,key],cwd=tmp,input=data,text=True,capture_output=True)
            self.assertNotEqual(run('init','../x').returncode,0)
            self.assertEqual(run('init').returncode,0)
            self.assertNotEqual(run('init').returncode,0)
            s=json.loads((Path(tmp)/'assessments/x/state.json').read_text())
            s['assessment'].update(status='paused',language='en',next_question_id='D03')
            self.assertEqual(run('save',data=json.dumps(s)).returncode,0)
            self.assertIn('D03',run('resume').stdout)
            self.assertNotEqual(run('save',data=json.dumps(s)).returncode,0)

    def test_duplicate(self):
        self.s['assets'].append(self.s['assets'][0])
        with self.assertRaises(ValueError):
            m.validate(self.s,'demo')


class KickoffTest(unittest.TestCase):
    def test_scope_and_exclusions(self):
        import csv
        s = m.fresh('demo', True)
        s['assets'].append(dict(s['assets'][0], asset_id='outside',
                                scope_status='excluded', exclusion_reason='separate assessment'))
        m.validate(s, 'demo')
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            m.export(s, folder)
            def read(name):
                with (folder / name).open(encoding='utf8') as stream:
                    return {row['asset_id']: row for row in csv.DictReader(stream)}
            scope = read('qscm-scope.csv')
            self.assertEqual(set(scope), {'api', 'idp', 'vpn'})
            self.assertEqual(scope['api']['dependencies'], 'idp | vpn')
            self.assertEqual(scope['vpn']['open_actions'], 'A1')
            self.assertEqual(set(read('qse-scope.csv')), {'api'})
            self.assertIn('outside', read('assets.csv'))
