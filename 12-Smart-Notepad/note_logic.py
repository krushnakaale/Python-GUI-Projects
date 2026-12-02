from pathlib import Path
import re

def stats(text):
    return len(text.split()), len(text), text.count('\n')+1 if text else 0

class Notes:
    def __init__(self, folder):
        self.folder=Path(folder); self.folder.mkdir(parents=True,exist_ok=True)
    def path(self,name):
        name=name.strip()
        if not re.fullmatch(r'[\w -]{1,80}',name) or name.upper() in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]}: raise ValueError('Use a valid note name (letters, numbers, spaces, hyphens).')
        return self.folder/(name+'.txt')
    def list(self,query=''):
        return sorted(p.stem for p in self.folder.glob('*.txt') if query.casefold() in p.stem.casefold())
    def save(self,name,text):
        p=self.path(name); tmp=p.with_suffix('.tmp'); tmp.write_text(text,encoding='utf-8'); tmp.replace(p)
    def read(self,name): return self.path(name).read_text(encoding='utf-8')
    def delete(self,name): self.path(name).unlink()
    def rename(self,old,new):
        p=self.path(new)
        if p.exists(): raise ValueError('Name already exists')
        self.path(old).rename(p)
