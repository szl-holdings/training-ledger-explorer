import hashlib
from szl_training_ledger_explorer.explorer import sha256_file


def test_sha256_file(tmp_path):
    p = tmp_path / "a.bin"
    p.write_bytes(b"hello estate")
    assert sha256_file(str(p)) == hashlib.sha256(b"hello estate").hexdigest()
