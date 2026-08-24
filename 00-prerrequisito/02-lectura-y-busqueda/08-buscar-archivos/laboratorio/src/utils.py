# Utilidades generales del sistema
import hashlib

def calcular_hash(archivo):
    """Calcula el hash SHA256 de un archivo."""
    sha256 = hashlib.sha256()
    with open(archivo, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()