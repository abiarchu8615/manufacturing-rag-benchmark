"""Read-only allowlisted evidence; no statistical computation."""
import csv, hashlib, io, json
from pathlib import Path
class EvidenceError(ValueError): pass
class Evidence:
    def __init__(self, root=None):
        self.root=Path(root or Path(__file__).parent/'evidence').resolve()
        entries=json.loads((self.root/'catalogue.json').read_text(encoding='utf-8'))
        self.entries={r['id']:r for r in entries}
        if len(entries)!=len(self.entries): raise EvidenceError('Duplicate evidence IDs')
    def read(self,id):
        if id not in self.entries: raise EvidenceError('Unsupported evidence ID: '+id)
        r=self.entries[id]; p=(self.root/r['file']).resolve()
        if p.parent!=self.root: raise EvidenceError('Unsafe evidence path')
        b=p.read_bytes()
        if hashlib.sha256(b).hexdigest()!=r['sha256']: raise EvidenceError('Checksum mismatch: '+id)
        return b
    def table(self,id):
        if self.entries.get(id,{}).get('kind')!='csv': raise EvidenceError('Not an approved CSV')
        return list(csv.DictReader(io.StringIO(self.read(id).decode('utf-8-sig'))))
    def json(self,id):
        if self.entries.get(id,{}).get('kind')!='json': raise EvidenceError('Not an approved JSON')
        return json.loads(self.read(id))
