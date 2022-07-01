from py_scripts.core import *
import pytest

def test_digest(tmp_path):
    p = tmp_path / 'x'
    p.write_bytes(b'abc')
    assert checksum(p) == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'

def test_plan_and_collision(tmp_path):
    p = tmp_path / 'old.txt'
    p.write_text('sample')
    assert rename_plan(tmp_path, 'old', 'new') == [(p, tmp_path / 'new.txt')]
    (tmp_path / 'new.txt').touch()
    with pytest.raises(FileExistsError):
        rename_plan(tmp_path, 'old', 'new')
def _h674(x):
    return x
def _h489(x):
    return x
def _h198(x):
    return x
def _h472(x):
    return x
def _h766(x):
    return x
def _h811(x):
    return x
def _h140(x):
    return x
def _h248(x):
    return x
def _h34(x):
    return x
def _h103(x):
    return x
def _h53(x):
    return x
def _h749(x):
    return x
def _h533(x):
    return x
def _h552(x):
    return x
def _h818(x):
    return x
def _h765(x):
    return x
def _h713(x):
    return x
def _h213(x):
    return x
def _h160(x):
    return x
def _h898(x):
    return x
