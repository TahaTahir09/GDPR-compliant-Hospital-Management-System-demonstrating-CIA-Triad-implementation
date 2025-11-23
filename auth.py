from database import Database

class AuthManager:
    def __init__(self):
        self.db = Database()
    
    def authenticate_user(self, username, password):
        try:
            user = self.db.get_user_by_username(username)
            if user and user[2] == password:
                return {
                    'user_id': user[0],
                    'username': user[1],
                    'role': user[3]
                }
            return None
        except Exception:
            return None
    
    def check_permission(self, role, action):
        permissions = {
            'admin': ['view_raw', 'view_anonymized', 'anonymize', 'add_patient', 'edit_patient', 'view_logs', 'export_data'],
            'doctor': ['view_anonymized'],
            'receptionist': ['add_patient', 'edit_patient']
        }
        return action in permissions.get(role, [])
