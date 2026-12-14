#!/usr/bin/env python3
"""Validate or selectively install the EDS catalog; never rewrite Agency indexes."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import tomllib

REPO = Path(__file__).resolve().parents[1]
DIVISION = 'executive-design-studio'
IDS = ('eds', 'eds-art', 'eds-curator', 'eds-data', 'eds-director',
       'eds-layout', 'eds-production', 'eds-review', 'eds-story')
META = {'label': 'EXECUTIVE DESIGN STUDIO', 'icon': 'Layers', 'color': '#AE4025'}
STANZA = '''<!-- EDS v1.2 -->
Para presentaciones ejecutivas, propuestas visuales o rediseño de diapositivas, usá EXECUTIVE DESIGN STUDIO. Cuando el usuario convoque “EDS” o “Executive Design Studio” con un encargo, aplicá Arquitecto en la sesión principal para seleccionar especialistas, dependencias y criterios de salida. Prevalece el encargo actual sobre memorias y sugerencias. Leé executive-design-studio/convocatoria.md y el contrato de operación dentro del CODEX_HOME activo (por defecto ~/.codex). Al inicio de cada encargo, Curaduría consulta novedades y estados de MEREVA mediante conectores autorizados y recupera modelos y contraejemplos antes de producir; si está sin conexión, registra sincronización pendiente. “EDS, aprendé de esta presentación” usa la misma ingesta autorizada. Los adjuntos temporales no se memorizan. Equipo completo requiere ocho contribuciones reales cuando hay delegación. Aplicá principios transferibles de PPTeador y ExecutiveVision disponibles sin universalizar datos, identidad o geometrías de un cliente. Producción entrega objetos editables; Revisión y Cerbero contrastan fuente, render y resultado. Conservá la identidad independiente del estudio y la marca del destinatario. Figma sólo de consulta. No atribuyas revisión independiente a trabajo secuencial ni entrenamiento de pesos a memoria indexada.
<!-- /EDS -->
'''


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def content(path: Path) -> bytes | None:
    return path.read_bytes() if path.exists() else None


def profile(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding='utf-8-sig')
    if not text.startswith('---\n'):
        raise ValueError(f'Missing frontmatter: {path.name}')
    _, front, body = text.split('---\n', 2)
    fields = {}
    for line in front.splitlines():
        if not line or line.startswith('#'):
            continue
        key, separator, value = line.partition(':')
        if not separator or key in fields:
            raise ValueError(f'Invalid or duplicate metadata: {path.name}')
        fields[key] = value.strip().strip('"').strip("'")
    if any(not fields.get(k) for k in ('id', 'name', 'description', 'color')):
        raise ValueError(f'Incomplete EDS profile: {path.name}')
    if fields['id'] != path.stem or fields['id'] not in IDS:
        raise ValueError(f'Unexpected EDS id: {path.name}')
    if fields['name'].startswith('IAG'):
        raise ValueError('EDS must remain an independent brand')
    return fields, body.lstrip('\n')


def validate(repo: Path = REPO) -> dict:
    actual = {p.stem for p in (repo / DIVISION).glob('*.md')}
    if actual != set(IDS):
        raise ValueError(f'Expected exactly nine EDS profiles: {sorted(actual)}')
    for stable in IDS:
        fields, body = profile(repo / DIVISION / f'{stable}.md')
        parsed = tomllib.loads(convert(fields, body).decode('utf8'))
        if parsed['name'] != stable or parsed['developer_instructions'] != body:
            raise ValueError(f'Conversion mismatch: {stable}')
    divisions = json.loads((repo / 'divisions.json').read_text(encoding='utf-8-sig'))
    if divisions['divisions'].get(DIVISION) != META:
        raise ValueError('EDS division metadata mismatch')
    return {'status': 'PASS', 'ids': list(IDS), 'contract_version': '1.0.0'}


def convert(fields: dict, body: str) -> bytes:
    data = {'name': fields['id'], 'description': fields['description'],
            'developer_instructions': body}
    return ''.join(k+' = '+json.dumps(v, ensure_ascii=False)+'\n' for k, v in data.items()).encode('utf8')


def resolve_catalog(path: Path | None) -> Path:
    if path is not None:
        return path.expanduser().resolve()
    appdata = os.environ.get('APPDATA')
    if not appdata:
        raise ValueError('Supply --catalog when Agency state is unavailable')
    state = Path(appdata) / 'com.zerologic.agency-agents-app/state/catalog.json'
    record = json.loads(state.read_text(encoding='utf-8-sig'))
    if record.get('kind') != 'userClone' or not record.get('path'):
        raise ValueError('Agency catalog is not an existing userClone')
    return Path(record['path']).resolve()


def update_stanza(previous: bytes) -> bytes:
    block = STANZA.encode('utf8')
    pattern = re.compile(rb'<!-- EDS[^\r\n]*-->.*?<!-- /EDS -->\r?\n?', re.DOTALL)
    matches = list(pattern.finditer(previous))
    if len(matches) > 1:
        raise ValueError('Multiple EDS instruction blocks; preserve for manual reconciliation')
    if matches:
        match = matches[0]
        return previous[:match.start()] + block + previous[match.end():]
    if b'<!-- EDS' in previous:
        raise ValueError('Unclosed EDS instructions; refusing to overwrite')
    return previous + (b'\n' if previous and not previous.endswith(b'\n') else b'') + block


def plan(catalog: Path, codex_home: Path, repo: Path = REPO) -> dict[Path, bytes]:
    validate(repo)
    catalog, codex_home = catalog.resolve(), codex_home.resolve()
    division_file = catalog / 'divisions.json'
    divisions = json.loads(division_file.read_text(encoding='utf-8-sig'))
    if not isinstance(divisions.get('divisions'), dict):
        raise ValueError('Unrecognized catalog division registry')
    if DIVISION in divisions['divisions'] and divisions['divisions'][DIVISION] != META:
        raise ValueError('Conflicting EDS division preserved')
    old = {p.stem.lower(): p for p in catalog.glob('*/*.md') if p.parent.name != DIVISION}
    if set(IDS) & set(old):
        raise ValueError('An EDS id already belongs to another division')
    desired = {}
    for stable in IDS:
        source = repo / DIVISION / f'{stable}.md'
        fields, body = profile(source)
        desired[catalog / DIVISION / source.name] = source.read_bytes()
        desired[codex_home / 'agents' / f'{stable}.toml'] = convert(fields, body)
    gov = codex_home / 'AGENTS.md'
    desired[gov] = update_stanza(content(gov) or b'')
    if DIVISION not in divisions['divisions']:
        divisions['divisions'][DIVISION] = META
        desired[division_file] = (json.dumps(divisions, ensure_ascii=False, indent=2)+'\n').encode('utf8')
    for p in desired:
        if p.is_symlink() or any(parent.is_symlink() for parent in p.parents):
            raise ValueError(f'Symlinked installation destination refused: {p}')
    return {p: b for p, b in desired.items() if content(p) != b}


def install(catalog: Path, codex_home: Path, apply: bool = False, repo: Path = REPO) -> dict:
    edits = plan(catalog, codex_home, repo)
    previous = {p.resolve(): digest(p.read_bytes()) for p in catalog.glob('*/*.md')
                if p.parent.name != DIVISION or p.stem not in IDS}
    result = {'status': 'READY' if edits else 'PASS', 'changes': len(edits),
              'preserved_profiles': len(previous), 'eds_profiles': len(IDS),
              'paths': [str(p) for p in edits]}
    if not apply or not edits:
        return result
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    backup = codex_home / 'backups' / ('eds-catalog-' + stamp)
    backup.mkdir(parents=True, exist_ok=False)
    originals = {p: content(p) for p in edits}
    entries = []
    for i, (p, value) in enumerate(originals.items()):
        slot = str(i) if value is not None else None
        if slot is not None:
            (backup / slot).write_bytes(value)
        entries.append({'path': str(p), 'original': slot,
                        'before_sha256': digest(value) if value is not None else None,
                        'installed_sha256': digest(edits[p])})
    manifest = {'schema_version': 1, 'roots': [str(catalog.resolve()), str(codex_home.resolve())],
                'entries': entries, 'preserved_profiles': {str(p): v for p, v in previous.items()}}
    manifest_path = backup / 'restore.json'
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding='utf8')
    done = []
    try:
        for p, value in edits.items():
            if content(p) != originals[p]:
                raise RuntimeError(f'Concurrent edit preserved: {p}')
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(value)
            done.append(p)
        if any(content(p) != value for p, value in edits.items()):
            raise RuntimeError('Installed content differs from plan')
        if any(not p.exists() or digest(p.read_bytes()) != value for p, value in previous.items()):
            raise RuntimeError('A previous profile changed during installation')
    except Exception:
        # Never overwrite a concurrent edit while recovering this transaction.
        for p in reversed(done):
            if content(p) != edits[p]:
                continue
            if originals[p] is None:
                p.unlink()
            else:
                p.write_bytes(originals[p])
        raise
    result.update(status='PASS', backup=str(manifest_path), profile_total=len(previous)+len(IDS))
    return result


def restore(manifest_path: Path, apply: bool = False) -> dict:
    manifest_path = manifest_path.resolve()
    data = json.loads(manifest_path.read_text(encoding='utf8'))
    roots = [Path(p).resolve() for p in data['roots']]
    restored, preserved, already = [], [], []
    for row in reversed(data['entries']):
        p = Path(row['path'])
        resolved = p.resolve()
        if not any(resolved == root or root in resolved.parents for root in roots):
            raise ValueError('Restore destination outside recorded roots')
        if p.is_symlink() or any(parent.is_symlink() for parent in p.parents):
            raise ValueError('Symlinked restore destination refused')
        now = content(p)
        if (digest(now) if now is not None else None) == row['before_sha256']:
            already.append(str(p)); continue
        if now is None or digest(now) != row['installed_sha256']:
            preserved.append(str(p)); continue
        original = row['original']
        value = None
        if original is not None:
            slot = manifest_path.parent / original
            if not str(original).isdigit() or slot.is_symlink():
                raise ValueError('Unsafe backup slot')
            value = slot.read_bytes()
            if digest(value) != row['before_sha256']:
                raise ValueError('Backup hash mismatch')
        if apply:
            if value is None:
                p.unlink()
            else:
                p.write_bytes(value)
        restored.append(str(p))
    return {'status': 'PARTIAL' if preserved else 'PASS', 'apply': apply,
            'restored': restored, 'preserved_later_edits': preserved, 'already_restored': already}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('validate')
    ins = sub.add_parser('install')
    ins.add_argument('--catalog', type=Path)
    ins.add_argument('--codex-home', type=Path, default=Path(os.environ.get('CODEX_HOME', str(Path.home()/'.codex'))))
    ins.add_argument('--apply', action='store_true')
    rev = sub.add_parser('restore')
    rev.add_argument('manifest', type=Path)
    rev.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.command == 'validate':
        result = validate()
    elif args.command == 'restore':
        result = restore(args.manifest, args.apply)
    else:
        result = install(resolve_catalog(args.catalog), args.codex_home.expanduser(), args.apply)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
