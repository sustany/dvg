"""Offline checks of tracked review materials. Python 3.10+."""
from pathlib import Path
import json, re, subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
HOST = None
CONFIGS = []

def require(truth, reason):
    if not truth:
        raise ValueError(reason)

def check_endpoint(url, host):
    parsed = urlsplit(url)
    require(parsed.scheme=='https' and parsed.netloc==host and
            (parsed.path=='/mcp' or parsed.path.startswith('/mcp/')), 'Unexpected connector destination')

def check_text(text):
    require(not re.search(r'-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{32,}|\bsk_live_[A-Za-z0-9]{20,}',text),'Possible credential marker')

def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError('Control unexpectedly passed')

def main():
    reject(check_text, '-----BEGIN '+'PRIVATE KEY-----')
    reject(check_endpoint, 'https://other.test/mcp','demo.test')
    reject(check_endpoint, 'http://demo.test/mcp','demo.test')
    paths = set(subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0'))-{''}
    required={'README.md','REVIEW-EXAMPLE.md','review/check.py','review/RESULTS.md',
              '.github/workflows/evidence.yml','review/'+'example.py',*CONFIGS}
    require(required<=paths, 'Missing evidence or configuration')
    for path in paths:
        require(Path(path).name not in {'package.json','requirements.txt','pyproject.toml','Pipfile','go.mod','Cargo.toml'},'Add a dependency review for the new manifest')
    count = 0
    for name in sorted(paths):
        path=ROOT/name
        require(path.is_file() and not path.is_symlink(), 'Unexpected file type')
        require(path.name not in {'.env','.npmrc','id_rsa','id_ed25519'},'Unexpected local settings')
        if path.suffix.lower() in {'.png','.jpg','.woff','.woff2','.pdf','.zip','.ico','.gif','.webp'}:
            continue
        raw=path.read_bytes()
        if b'\x00' in raw[:2048]:
            continue
        text=raw.decode('utf8',errors='replace')
        check_text(text)
        count+=1
        if name in CONFIGS:
            servers=json.loads(text)['mcpServers']
            require(len(servers)==1,'Expected one connector')
            check_endpoint(next(iter(servers.values()))['url'], HOST)
        if name.endswith('.json') and HOST:
            json.loads(text)
        if name in {'review/RESULTS.md','README.md'}:
            require(('review/RESULTS.md' in text) if name=='README.md' else 'example.' in text, 'Missing reproduction link')
    print('Checked',count,'tracked text files and',len(CONFIGS),'connector destinations. Three controls rejected.')
if __name__=='__main__':
    main()
