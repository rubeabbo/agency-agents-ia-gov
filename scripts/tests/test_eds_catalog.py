"""EDS deployment and real converter/install contract; all mutations are temporary."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('eds_catalog', ROOT/'scripts/eds-catalog.py')
EDS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EDS)


def bash_path():
    if os.name == 'nt':
        git = shutil.which('git')
        if git:
            bundled = Path(git).parents[1]/'bin/bash.exe'
            if bundled.exists():
                return str(bundled)
    return shutil.which('bash')


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='eds-catalog-test-')
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.catalog = self.base/'catalog'
        self.home = self.base/'codex-home'
        (self.catalog/'other').mkdir(parents=True)
        self.home.mkdir()
        self.other = self.catalog/'other/prior.md'
        self.other.write_text('---\nname: Existing specialist\n---\nLocal edits stay.\n', encoding='utf8')
        (self.catalog/'divisions.json').write_text(json.dumps({'divisions': {'other': {'label':'Other','icon':'Box','color':'#123456'}}}),encoding='utf8')
        (self.home/'AGENTS.md').write_bytes(b'Existing foreign instructions.\n')

    def test_inventory_has_nine_stable_ids_and_independent_brand(self):
        self.assertEqual(EDS.validate()['status'], 'PASS')
        self.assertEqual(len(EDS.IDS),9)
        self.assertFalse(any(EDS.profile(ROOT/EDS.DIVISION/(stable+'.md'))[0]['name'].startswith('IAG') for stable in EDS.IDS))

    def test_diagnostic_is_read_only_and_second_install_is_idempotent(self):
        before = self.other.read_bytes()
        preview = EDS.install(self.catalog,self.home)
        self.assertEqual(preview['changes'],20)
        self.assertFalse((self.home/'agents').exists())
        installed = EDS.install(self.catalog,self.home,True)
        self.assertEqual(installed['profile_total'],10)
        self.assertEqual(self.other.read_bytes(), before)
        self.assertEqual(EDS.install(self.catalog,self.home,True)['changes'],0)
        self.assertEqual(len(list((self.catalog/EDS.DIVISION).glob('*.md'))),9)
        self.assertEqual(len(list((self.home/'agents').glob('eds*.toml'))),9)
        instructions = (self.home/'AGENTS.md').read_bytes()
        self.assertTrue(instructions.startswith(b'Existing foreign instructions.\n'))
        self.assertEqual(instructions.count(b'<!-- EDS'),1)
        for stable in EDS.IDS:
            parsed=tomllib.loads((self.home/'agents'/(stable+'.toml')).read_text(encoding='utf8'))
            self.assertEqual(parsed['name'],stable)

    def test_replace_prior_stanza_preserves_surrounding_instructions(self):
        previous=b'Before\n<!-- EDS v1.1 -->\nOld route\n<!-- /EDS -->\nAfter\n'
        result=EDS.update_stanza(previous)
        self.assertTrue(result.startswith(b'Before\n<!-- EDS v1.2 -->'))
        self.assertTrue(result.endswith(b'After\n'))
        self.assertEqual(EDS.update_stanza(result),result)

    def test_duplicate_or_unclosed_stanza_is_not_rewritten(self):
        for previous in (b'<!-- EDS v1 -->\n',EDS.STANZA.encode()*2):
            with self.assertRaises(ValueError):
                EDS.update_stanza(previous)

    def test_restore_preserves_later_user_edits(self):
        original_div=(self.catalog/'divisions.json').read_bytes()
        installed=EDS.install(self.catalog,self.home,True)
        edited=self.home/'agents/eds-data.toml'
        edited.write_text('User changes after install.',encoding='utf8')
        result=EDS.restore(Path(installed['backup']),True)
        self.assertEqual(result['preserved_later_edits'],[str(edited)])
        self.assertEqual(edited.read_text(encoding='utf8'),'User changes after install.')
        self.assertEqual((self.home/'AGENTS.md').read_bytes(),b'Existing foreign instructions.\n')
        self.assertEqual((self.catalog/'divisions.json').read_bytes(),original_div)
        self.assertEqual(self.other.read_text(encoding='utf8'),'---\nname: Existing specialist\n---\nLocal edits stay.\n')

    def test_id_collision_preserved(self):
        (self.catalog/'other/eds.md').write_text('A prior id owned elsewhere.',encoding='utf8')
        with self.assertRaises(ValueError):
            EDS.install(self.catalog,self.home,True)
        self.assertFalse((self.home/'agents').exists())

    def test_extra_eds_profile_preserved(self):
        (self.catalog/EDS.DIVISION).mkdir()
        extra=self.catalog/EDS.DIVISION/'eds-new-local.md'
        extra.write_text('Locally added specialist.',encoding='utf8')
        installed=EDS.install(self.catalog,self.home,True)
        self.assertEqual(installed['profile_total'],11)
        self.assertEqual(extra.read_text(encoding='utf8'),'Locally added specialist.')

    def test_conflicting_division_not_overwritten(self):
        p=self.catalog/'divisions.json'
        p.write_text(json.dumps({'divisions':{EDS.DIVISION:{'label':'Local override'}}}),encoding='utf8')
        before=p.read_bytes()
        with self.assertRaises(ValueError):
            EDS.install(self.catalog,self.home,True)
        self.assertEqual(p.read_bytes(),before)


@unittest.skipUnless(bash_path(),'Bash is required for real shell converter contract')
class ShellContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='eds-shell-test-')
        self.addCleanup(self.tmp.cleanup)
        self.repo=Path(self.tmp.name)/'repo'
        (self.repo/'scripts').mkdir(parents=True)
        for name in ('convert.sh','lib.sh','install.sh'):
            shutil.copyfile(ROOT/'scripts'/name,self.repo/'scripts'/name)
        shutil.copytree(ROOT/EDS.DIVISION,self.repo/EDS.DIVISION)
        (self.repo/'divisions.json').write_text(json.dumps({'divisions':{EDS.DIVISION:EDS.META}},indent=2),encoding='utf8')
        self.out=Path(self.tmp.name)/'converted'
        self.dest=Path(self.tmp.name)/'installed'

    def run_shell(self,*args,ok=True):
        env=os.environ.copy()
        env['NO_COLOR']='1'
        proc=subprocess.run([bash_path(),*args],cwd=self.repo,env=env,text=True,encoding='utf8',capture_output=True)
        if ok:
            self.assertEqual(proc.returncode,0,proc.stdout+'\n'+proc.stderr)
        return proc

    def test_real_converter_and_selected_install_keep_exact_ids(self):
        self.run_shell('scripts/convert.sh','--tool','codex','--out',str(self.out))
        files=list((self.out/'codex/agents').glob('*.toml'))
        self.assertEqual({p.stem for p in files},set(EDS.IDS))
        for p in files:
            parsed=tomllib.loads(p.read_text(encoding='utf8'))
            self.assertEqual(parsed['name'],p.stem)
        # General install uses the same id selection as the converter.
        shutil.copytree(self.out/'codex',self.repo/'integrations/codex')
        self.run_shell('scripts/install.sh','--tool','codex','--division',EDS.DIVISION,
                       '--path',str(self.dest),'--no-interactive','--no-convert')
        self.assertEqual({p.stem for p in self.dest.glob('*.toml')},set(EDS.IDS))

    def test_unsafe_id_rejected_before_existing_output_is_cleaned(self):
        source=self.repo/EDS.DIVISION/'eds-data.md'
        source.write_text(source.read_text(encoding='utf8').replace('id: eds-data','id: ../escape'),encoding='utf8')
        sentinel=self.out/'codex/agents/existing.toml'
        sentinel.parent.mkdir(parents=True)
        sentinel.write_text('Existing output.',encoding='utf8')
        result=self.run_shell('scripts/convert.sh','--tool','codex','--out',str(self.out),ok=False)
        self.assertNotEqual(result.returncode,0)
        self.assertEqual(sentinel.read_text(encoding='utf8'),'Existing output.')


if __name__=='__main__':
    unittest.main()
