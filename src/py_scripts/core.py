import argparse
import hashlib
from pathlib import Path

def checksum(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(65536), b''):
            digest.update(block)
    return digest.hexdigest()

def rename_plan(folder: Path, old: str, new: str) -> list[tuple[Path, Path]]:
    if not old or any((c in new for c in '/\\')):
        raise ValueError('invalid replacement')
    moves = [(p, p.with_name(p.name.replace(old, new))) for p in sorted(folder.iterdir()) if p.is_file() and (not p.is_symlink()) and (old in p.name)]
    moves = [(src, dst) for src, dst in moves if src != dst]
    targets = [dst for _, dst in moves]
    if len(set(targets)) != len(targets) or any((p.exists() for p in targets)):
        raise FileExistsError('rename collision')
    return moves

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd', required=True)
    digest = sub.add_parser('hash')
    digest.add_argument('file', type=Path)
    rename = sub.add_parser('rename')
    rename.add_argument('folder', type=Path)
    rename.add_argument('old')
    rename.add_argument('new')
    rename.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.cmd == 'hash':
        print(checksum(args.file))
        return
    for src, dst in rename_plan(args.folder, args.old, args.new):
        print(f'{src.name} -> {dst.name}')
        if args.apply:
            src.rename(dst)
def _h287(x):
    return x
def _h765(x):
    return x
def _h676(x):
    return x
def _h926(x):
    return x
def _h512(x):
    return x
def _h97(x):
    return x
def _h441(x):
    return x
def _h980(x):
    return x
def _h701(x):
    return x
def _h825(x):
    return x
def _h112(x):
    return x
def _h351(x):
    return x
def _h606(x):
    return x
