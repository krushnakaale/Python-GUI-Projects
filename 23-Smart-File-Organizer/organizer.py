from pathlib import Path
import shutil
import json
import hashlib

GROUPS={'Images':'.jpg .jpeg .png .webp .gif','Videos':'.mp4 .mkv .mov','Documents':'.pdf .docx .txt .xlsx .pptx','Audio':'.mp3 .wav .flac','Archives':'.zip .rar .7z','Code':'.py .js .html .css .java .cpp'}
def category(path):
    return next((k for k,v in GROUPS.items() if Path(path).suffix.lower() in v.split()),'Other')
def scan(folder):
    root=Path(folder).resolve(strict=True)
    if not root.is_dir(): raise ValueError('Choose a folder')
    return [(p,category(p)) for p in sorted(root.iterdir()) if p.is_file() and not p.is_symlink() and not p.name.startswith('.')]
def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def organize(folder,move=False):
    root=Path(folder).resolve(strict=True); out=root/'Organized'; journal=root/'.file-studio.json'
    if journal.exists() or journal.is_symlink(): raise ValueError('Undo previous batch before starting another')
    if out.is_symlink(): raise ValueError('Unsafe output folder')
    records=[]
    with journal.open('x') as f: json.dump(records,f)
    for src,group in scan(root):
        destdir=out/group
        if destdir.is_symlink(): raise ValueError('Unsafe category folder')
        destdir.mkdir(parents=True,exist_ok=True)
        dst=destdir/src.name; i=1
        while dst.exists() or dst.is_symlink():
            dst=destdir/f'{src.stem}_{i}{src.suffix}'; i+=1
        h=digest(src)
        with dst.open('xb') as target, src.open('rb') as source: shutil.copyfileobj(source,target)
        if digest(dst)!=h: raise ValueError('Source changed during copy; original retained')
        records.append({'source':src.name,'destination':str(dst.relative_to(root)),'hash':h,'move':move})
        journal.write_text(json.dumps(records),encoding='utf8')
        if move: src.unlink()
    return records

def undo(folder):
    root=Path(folder).resolve(strict=True); journal=root/'.file-studio.json'
    if journal.is_symlink(): raise ValueError('Unsafe journal')
    records=json.loads(journal.read_text(encoding='utf8'))
    for r in records[:]:
        src=root/r['source']; dst=root/r['destination']
        if src.parent!=root or not dst.resolve().is_relative_to(root/'Organized') or dst.is_symlink() or dst.parent.is_symlink(): raise ValueError('Unsafe journal path')
        if not dst.is_file() or digest(dst)!=r['hash']: raise ValueError('Output changed; undo stopped')
        if r['move']:
            if src.exists() or src.is_symlink(): raise ValueError('Original path occupied; undo stopped')
            with src.open('xb') as target, dst.open('rb') as source: shutil.copyfileobj(source,target)
        dst.unlink(); records.remove(r); journal.write_text(json.dumps(records),encoding='utf8')
    journal.unlink()
