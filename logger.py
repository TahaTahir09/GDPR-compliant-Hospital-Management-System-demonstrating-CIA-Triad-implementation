from database import Database

class Logger:
    def __init__(self):
        self.db = Database()
    
    def log_action(self, user_id, role, action, details=""):
        try:
            self.db.add_log(user_id, role, action, details)
            return True
        except Exception:
            return False
    
    def get_all_logs(self):
        return self.db.get_all_logs()
    
    def export_logs(self):
        return self.db.export_logs_csv()
