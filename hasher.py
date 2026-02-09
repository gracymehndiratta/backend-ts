import hashlib

def compute_hash(file_bytes: bytes) -> str:
    sha256 = hashlib.sha256()
    sha256.update(file_bytes)
    return "0x" + sha256.hexdigest()
