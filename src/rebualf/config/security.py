import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from .settings import settings

class EncryptionManager:
    """Gerenciador simples de criptografia"""
    
    def __init__(self):
        self.fernet = self._create_fernet(settings.ENCRYPTION_KEY.encode())
    
    def _create_fernet(self, password: bytes) -> Fernet:
        salt = b'rebualf_backup_salt_2024'
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password))
        return Fernet(key)
    
    def encrypt_string(self, text: str) -> str:
        """Criptografa uma string"""
        encrypted = self.fernet.encrypt(text.encode())
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt_string(self, encrypted_text: str) -> str:
        """Descriptografa uma string"""
        encrypted_bytes = base64.urlsafe_b64decode(encrypted_text.encode())
        decrypted = self.fernet.decrypt(encrypted_bytes)
        return decrypted.decode()

# Instância global
encryption = EncryptionManager()