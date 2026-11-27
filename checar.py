"""Testa todos os links de sites.md e diz quais estão fora do ar.

Uso:  python checar.py            (todos)
      python checar.py godly      (só os que têm "godly" no endereço)

403 e 429 contam como "no ar": são sites que bloqueiam robô e abrem normal no navegador.
"""
import re, sys, pathlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")

LISTA = pathlib.Path(__file__).with_name('sites.md')
filtro = sys.argv[1].lower() if len(sys.argv) > 1 else ''
links = [(n, u) for n, u in re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)', LISTA.read_text(encoding='utf-8')) if filtro in u.lower()]


def testa(item):
    nome, url = item
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return nome, url, r.status, 'ok'
    except urllib.error.HTTPError as e:
        return nome, url, e.code, 'bloqueia robô' if e.code in (401, 403, 429, 503) else 'FORA'
    except Exception as e:  # sem resposta, DNS, certificado
        return nome, url, 0, 'FORA'


with ThreadPoolExecutor(16) as ex:
    res = list(ex.map(testa, links))

fora = [r for r in res if r[3] == 'FORA']
robo = [r for r in res if r[3] == 'bloqueia robô']
print(f'{len(res)} links testados: {len(res) - len(fora)} no ar, {len(fora)} fora.')
if robo:
    print('Bloqueiam robô (abrem no navegador): ' + ', '.join(r[0] for r in robo))
for nome, url, code, _ in fora:
    print(f'FORA  {code or "sem resposta"}  {nome}  {url}')
