# TESTING CHECKLIST

Use this checklist to verify all features are working correctly before submission.

## Pre-Testing Setup

- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Start application: `streamlit run app.py`
- [ ] Application opens in browser at http://localhost:8501

---

## Privacy & GDPR Compliance (20 marks)

### Consent Banner
- [ ] Consent banner appears on first visit
- [ ] Cannot access system without clicking "I Consent"
- [ ] Consent persists during session

### Data Retention Policy
- [ ] Login as admin
- [ ] Navigate to "System Status"
- [ ] Data retention slider visible (30-365 days)
- [ ] Information message displays selected retention period

### Anonymization
- [ ] Add a patient with clear name and contact
- [ ] Go to "Anonymize Data" section
- [ ] Click "Anonymize All Patient Data"
- [ ] Verify name changed to ANON_XXXX format
- [ ] Verify contact changed to XXX-XXX-XXXX format

### Data Export (Right to Access)
- [ ] Export patient data as CSV
- [ ] Export audit logs as CSV
- [ ] CSV files download successfully
- [ ] CSV files contain correct data

**Score: ___/20**

---

## Confidentiality Implementation (20 marks)

### Authentication
- [ ] Login page displays correctly
- [ ] Login with admin/admin123 works
- [ ] Login with wrong password shows error
- [ ] System doesn't crash on failed login

### Role-Based Access Control (RBAC)

#### Admin Role
- [ ] Login as admin/admin123
- [ ] Can access Patient Management
- [ ] Can access Anonymize Data
- [ ] Can access Audit Logs
- [ ] Can access System Status
- [ ] Can view raw patient data
- [ ] Can view anonymized data
- [ ] Can add patients
- [ ] Can edit patients
- [ ] Can export data

#### Doctor Role
- [ ] Logout from admin
- [ ] Login as Dr. Bob/doc123
- [ ] Can ONLY view anonymized patient data
- [ ] Cannot access Patient Management
- [ ] Cannot access Audit Logs
- [ ] Cannot access System Status
- [ ] Cannot see real names
- [ ] Cannot see real contact numbers

#### Receptionist Role
- [ ] Logout from doctor
- [ ] Login as Alice_recep/rec123
- [ ] Can add new patients
- [ ] Can edit patient diagnosis
- [ ] Cannot view patient names (shown as [HIDDEN])
- [ ] Cannot view patient contacts (shown as [HIDDEN])
- [ ] Cannot access Audit Logs
- [ ] Cannot access System Status

### Data Masking
- [ ] Name masking: "John Doe" → "ANON_1021" format
- [ ] Contact masking: "555-123-4592" → "XXX-XXX-4592" format
- [ ] Original data preserved in database
- [ ] Anonymized data stored separately

### Encryption (Bonus)
- [ ] Check encryption.key file created
- [ ] Fernet encryption implemented in code
- [ ] Hashlib SHA-256 implemented in code

**Score: ___/20**

---

## Integrity (Logging & Validation) (20 marks)

### Activity Logging
- [ ] Login as admin
- [ ] Perform action: Add patient
- [ ] Go to Audit Logs
- [ ] Verify login action logged
- [ ] Verify add_patient action logged
- [ ] Log shows correct username
- [ ] Log shows correct role
- [ ] Log shows timestamp
- [ ] Log shows action details

### Log Tracking
- [ ] Login logged
- [ ] Add patient logged
- [ ] Edit patient logged
- [ ] Anonymize data logged
- [ ] View anonymized data logged (doctor)
- [ ] Logout logged

### Audit Log Features
- [ ] Logs displayed in table format
- [ ] Logs ordered by timestamp (newest first)
- [ ] Export logs to CSV works
- [ ] Only admin can access logs

### Activity Analytics (Bonus)
- [ ] Action distribution bar chart displays
- [ ] Role-based pie chart displays
- [ ] Charts update with new actions

### Database Validation
- [ ] Usernames are unique
- [ ] Roles restricted to admin/doctor/receptionist
- [ ] Patient fields marked NOT NULL work
- [ ] Foreign key relationship exists

**Score: ___/20**

---

## Availability & Reliability (15 marks)

### Error Handling
- [ ] Enter wrong password - shows error message
- [ ] System doesn't crash
- [ ] Can try logging in again
- [ ] Database errors handled gracefully

### Backup & Recovery
- [ ] Export patients to CSV
- [ ] Export logs to CSV
- [ ] Files created successfully
- [ ] Files contain valid data

### System Status Monitoring
- [ ] Login as admin
- [ ] Navigate to System Status
- [ ] Database status shows "Online"
- [ ] Total patients count displayed
- [ ] Total log entries count displayed
- [ ] Last sync timestamp shown

### System Reliability
- [ ] Add multiple patients without errors
- [ ] Edit multiple patients without errors
- [ ] Switch between roles without errors
- [ ] Logout and login multiple times works

**Score: ___/15**

---

## Dashboard Functionality & Design (10 marks)

### User Interface
- [ ] Login page clean and professional
- [ ] Default credentials shown
- [ ] Forms are well-organized
- [ ] Tables display data clearly
- [ ] Buttons are labeled clearly
- [ ] No emojis used (as requested)

### Navigation
- [ ] Sidebar navigation works
- [ ] Tab navigation works
- [ ] User info displayed in sidebar
- [ ] Logout button accessible
- [ ] Page doesn't require scrolling excessively

### Admin Dashboard
- [ ] Navigation menu has 4 options
- [ ] Patient Management has 3 tabs
- [ ] Anonymize Data section clear
- [ ] Audit Logs section functional
- [ ] System Status section informative

### Doctor Dashboard
- [ ] Simple, focused interface
- [ ] Anonymized data table displays
- [ ] No unnecessary options shown

### Receptionist Dashboard
- [ ] 2 tabs: Add Patient, Edit Patient
- [ ] Forms are clear and functional
- [ ] Sensitive fields properly hidden

### Data Presentation
- [ ] Tables use full width
- [ ] Data readable and organized
- [ ] Export buttons visible
- [ ] Metrics displayed clearly

**Score: ___/10**

---

## Documentation & Screenshots (10 marks)

### Assignment4.ipynb
- [ ] Opens without errors
- [ ] Contains step-by-step implementation
- [ ] Has proper comments
- [ ] Shows code execution
- [ ] Includes explanations
- [ ] Maps CIA components
- [ ] Documents GDPR features

### README.md
- [ ] Project overview present
- [ ] Installation instructions clear
- [ ] Features documented with locations
- [ ] Database schema explained
- [ ] Default credentials listed
- [ ] File structure shown
- [ ] Evaluation rubric mapped

### EVALUATION_MAPPING.md
- [ ] All 7 components mapped
- [ ] Line numbers provided
- [ ] Implementation details explained
- [ ] Bonus features documented

### QUICK_START.md
- [ ] Setup instructions clear
- [ ] Running instructions provided
- [ ] Testing guide included
- [ ] Common issues addressed

### Additional Documentation
- [ ] requirements.txt complete
- [ ] setup.bat works
- [ ] PROJECT_SUMMARY.md comprehensive

**Score: ___/10**

---

## Presentation/Demo (5 marks)

### Working Application
- [ ] Application starts without errors
- [ ] All features functional
- [ ] No crashes during demo
- [ ] Professional appearance

### Demo Flow
- [ ] Can demonstrate admin features
- [ ] Can demonstrate doctor features
- [ ] Can demonstrate receptionist features
- [ ] Can show anonymization working
- [ ] Can show audit logs
- [ ] Can explain CIA implementation

**Score: ___/5**

---

## Bonus Features (+2 marks)

### Fernet Encryption
- [ ] encryption.key file generated
- [ ] Encrypt/decrypt functions implemented
- [ ] Reversible anonymization possible

### Activity Graphs
- [ ] Bar chart shows action distribution
- [ ] Pie chart shows actions by role
- [ ] Charts are interactive (Plotly)
- [ ] Charts update with new data

### Data Retention Timer
- [ ] Slider allows 30-365 days
- [ ] Current value displayed
- [ ] Information message shows policy

### Consent Banner
- [ ] Appears on first access
- [ ] Blocks system until consent given
- [ ] GDPR compliant message
- [ ] Persists during session

**Bonus Score: ___/2**

---

## TOTAL SCORE CALCULATION

- Privacy & GDPR Compliance: ___/20
- Confidentiality Implementation: ___/20
- Integrity (Logging & Validation): ___/20
- Availability & Reliability: ___/15
- Dashboard Functionality & Design: ___/10
- Documentation & Screenshots: ___/10
- Presentation/Demo: ___/5
- **SUBTOTAL: ___/100**
- Bonus Features: ___/2
- **TOTAL: ___/102**

---

## Issues Found During Testing

| Issue | Severity | Status | Solution |
|-------|----------|--------|----------|
|       |          |        |          |
|       |          |        |          |
|       |          |        |          |

---

## Pre-Submission Checklist

- [ ] All tests passed
- [ ] No critical errors
- [ ] Screenshots taken for report
- [ ] Video demo recorded (optional)
- [ ] PDF report prepared
- [ ] All files included in submission
- [ ] Code comments appropriate
- [ ] No emojis in code or UI
- [ ] Assignment4.ipynb complete
- [ ] README.md accurate

---

## Final Verification

Date Tested: _______________
Tested By: _______________
Ready for Submission: [ ] YES [ ] NO

Notes:
_____________________________________________________________
_____________________________________________________________
_____________________________________________________________
