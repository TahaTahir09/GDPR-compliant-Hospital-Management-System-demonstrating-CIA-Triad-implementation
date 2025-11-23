import hashlib
from cryptography.fernet import Fernet
import os

class DataProtection:
    def __init__(self):
        self.key = self._get_or_create_key()
        self.cipher = Fernet(self.key)
    
    def _get_or_create_key(self):
        key_file = 'encryption.key'
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            return key
    
    def hash_data(self, data):
        return hashlib.sha256(data.encode()).hexdigest()
    
    def encrypt_data(self, data):
        return self.cipher.encrypt(data.encode()).decode()
    
    def decrypt_data(self, encrypted_data):
        try:
            return self.cipher.decrypt(encrypted_data.encode()).decode()
        except Exception:
            return None
    
    def mask_name(self, name, patient_id):
        return f"ANON_{patient_id:04d}"
    
    def mask_contact(self, contact):
        if len(contact) >= 4:
            return "XXX-XXX-" + contact[-4:]
        return "XXX-XXX-XXXX"
    
    def anonymize_patient_data(self, patient_id, name, contact):
        anon_name = self.mask_name(name, patient_id)
        anon_contact = self.mask_contact(contact)
        return anon_name, anon_contact
