"""Run the passage tests in a clean temporary directory with the frozen v2 data."""
from pathlib import Path
import tempfile, shutil, subprocess, sys
D=Path(__file__).resolve().parent
if not __debug__ or sys.version_info<(3,11):
    raise RuntimeError("Use Python 3.11 or later with assertions enabled.")
with tempfile.TemporaryDirectory() as td:
    folder=Path(td)/'trace'
    folder.mkdir()
    for name in ('methods/register.json','ideas/catalogue.json','route/rows.json','route/paths.json','route/README.md'):
        out=folder.parent/'v2'/name
        out.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(D.parent/'v2'/name,out)
    for file in D.iterdir():
        if file.is_file() and file.suffix in ('.py','.json'):
            shutil.copyfile(file,folder/file.name)
    for script in ('study.py','compare.py','extensions.py','sensitivity.py','model-study.py','make_atlas.py'):
        subprocess.run([sys.executable,'-B','-X','utf8',script],cwd=folder,check=True)
    assert (folder/'comparisons.html').read_text(encoding='utf8').count('<article>')==116
    assert (folder/'atlas.tex').read_text(encoding='utf8').count(r'\hypertarget{atlas-')==58
    assert (folder/'witnesses.html').read_text(encoding='utf8').count('<article id=')==205
    assert (folder/'joins.tex').read_text(encoding='utf8').count(r'\hypertarget{join-')==34
    assert (folder/'historical.html').read_text(encoding='utf8').count('<article id=')==65
    import json
    a=json.loads((folder/'chronology.json').read_text(encoding='utf8'))
    assert len(a['pool'])==122 and len(a['selected_2019'])==65 and a['cutoffs']['2019']['missing']==[]
    assert (folder/'dated-grid.tex').read_text(encoding='utf8').count('hyperlink')==65
    print('Passage comparisons, support counts, matching witnesses, synthetic scorer and atlas passed.')
