# QUICK START GUIDE

## Installation

1. Open PowerShell or Command Prompt in the project directory
2. Run the setup script:
   ```
   setup.bat
   ```
   OR manually install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

Execute the following command:
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Default User Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Doctor | Dr. Bob | doc123 |
| Receptionist | Alice_recep | rec123 |

## Testing Each Role

### 1. Admin User (Full Access)
- Login with: admin / admin123
- Click "I Consent" on the GDPR banner
- Navigate through all sections:
  - **Patient Management**: Add, view, edit patients
  - **Anonymize Data**: Click to anonymize all patient records
  - **Audit Logs**: View all system activity with charts
  - **System Status**: Check system health and configure retention

### 2. Doctor User (View Anonymized Only)
- Logout from admin
- Login with: Dr. Bob / doc123
- Click "I Consent"
- View anonymized patient data only
- Notice: Real names and contacts are hidden

### 3. Receptionist User (Add/Edit Only)
- Logout from doctor
- Login with: Alice_recep / rec123
- Click "I Consent"
- Add new patient records
- Edit patient diagnoses (names/contacts are hidden)

## Key Features to Test

### Confidentiality (Privacy & GDPR - 20 marks)
- Login with different roles to see access restrictions
- Add a patient as admin, then view as doctor (anonymized)
- Try to access logs as doctor (denied)

### Integrity (Logging - 20 marks)
- Login as admin
- Perform various actions (add patient, anonymize data)
- Go to "Audit Logs" to see all actions tracked
- Export logs as CSV

### Availability (Reliability - 15 marks)
- Try logging in with wrong password (error handled gracefully)
- Export patient data as CSV (backup functionality)
- Check system status metrics

### Bonus Features (+2 marks)
- View activity graphs in Audit Logs section
- Configure data retention period in System Status
- Notice the consent banner on first login

## File Structure

```
project/
├── app.py                 # Main Streamlit application
├── database.py           # Database operations
├── auth.py               # Authentication & RBAC
├── anonymization.py      # Data protection & encryption
├── logger.py             # Logging system
├── Assignment4.ipynb     # Step-by-step documentation
├── requirements.txt      # Dependencies
├── README.md            # Full documentation
├── EVALUATION_MAPPING.md # Rubric component mapping
├── setup.bat            # Windows setup script
└── QUICK_START.md       # This file
```

## Common Issues

### Issue: Module not found
**Solution**: Run `pip install -r requirements.txt`

### Issue: Database locked
**Solution**: Close other instances of the app and restart

### Issue: Port already in use
**Solution**: Stop other Streamlit apps or use a different port:
```bash
streamlit run app.py --server.port 8502
```

## Evaluation Components Checklist

- [ ] Privacy & GDPR Compliance (20 marks) - Consent banner, data retention
- [ ] Confidentiality Implementation (20 marks) - RBAC, encryption, masking
- [ ] Integrity (20 marks) - Audit logs, validation, tracking
- [ ] Availability & Reliability (15 marks) - Error handling, backup, monitoring
- [ ] Dashboard Functionality (10 marks) - Clean UI, role-based views
- [ ] Documentation (10 marks) - README, Assignment4.ipynb, EVALUATION_MAPPING.md
- [ ] Presentation/Demo (5 marks) - Working application
- [ ] Bonus Features (+2 marks) - Fernet encryption, graphs, retention, consent

## For Report Screenshots

### Login Screen
- Capture the login page with consent banner

### Admin Dashboard
- Patient Management tab with data table
- Anonymize Data screen showing before/after
- Audit Logs with activity graphs
- System Status with metrics

### Doctor Dashboard
- Anonymized patient data view

### Receptionist Dashboard
- Add patient form
- Edit patient screen with hidden fields

### Audit Logs
- Log table showing tracked actions
- Activity distribution chart
- Role-based pie chart

## Video Demo Outline (2-3 minutes)

1. **Introduction** (15 sec)
   - Project title and CIA Triad focus

2. **Admin Role Demo** (60 sec)
   - Login and consent
   - Add a patient
   - Anonymize data
   - View audit logs
   - Show activity graphs

3. **Doctor Role Demo** (30 sec)
   - Login as doctor
   - Show anonymized data only
   - Highlight privacy protection

4. **Receptionist Role Demo** (30 sec)
   - Login as receptionist
   - Add patient
   - Show restricted access to sensitive data

5. **Conclusion** (15 sec)
   - Recap CIA Triad implementation
   - GDPR compliance features

## Support

For detailed implementation information:
- Check `EVALUATION_MAPPING.md` for code locations
- Review `Assignment4.ipynb` for step-by-step guide
- Read `README.md` for comprehensive documentation
