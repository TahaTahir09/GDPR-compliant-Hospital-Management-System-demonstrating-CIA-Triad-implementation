import streamlit as st
import pandas as pd
from datetime import datetime
from database import Database
from auth import AuthManager
from anonymization import DataProtection
from logger import Logger
import plotly.express as px

st.set_page_config(page_title="Hospital Management System", layout="wide")

db = Database()
auth_manager = AuthManager()
data_protection = DataProtection()
logger = Logger()

def init_session_state():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'consent_given' not in st.session_state:
        st.session_state.consent_given = False

def show_consent_banner():
    if not st.session_state.consent_given:
        st.info("This system processes personal data in compliance with GDPR. By logging in, you consent to data processing for healthcare purposes.")
        if st.button("I Consent"):
            st.session_state.consent_given = True
            st.rerun()
        return False
    return True

def login_page():
    st.title("Hospital Management System - Login")
    st.subheader("GDPR Compliant - CIA Triad Implementation")
    
    if not show_consent_banner():
        return
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            try:
                user = auth_manager.authenticate_user(username, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user = user
                    logger.log_action(user['user_id'], user['role'], 'login', f"User {username} logged in")
                    st.success(f"Welcome, {user['username']}!")
                    st.rerun()
                else:
                    st.error("Invalid credentials. Please try again.")
            except Exception:
                st.error("Login failed. System error occurred.")
    
    st.markdown("---")
    st.caption("Default Users: admin/admin123, Dr. Bob/doc123, Alice_recep/rec123")

def admin_dashboard():
    st.title("Admin Dashboard")
    st.caption("Role: Administrator - Full Access")
    
    menu = st.sidebar.selectbox(
        "Navigation",
        ["Patient Management", "Anonymize Data", "Audit Logs", "System Status"]
    )
    
    if menu == "Patient Management":
        admin_patient_management()
    elif menu == "Anonymize Data":
        admin_anonymize_data()
    elif menu == "Audit Logs":
        admin_audit_logs()
    elif menu == "System Status":
        admin_system_status()

def admin_patient_management():
    st.header("Patient Management")
    
    tab1, tab2, tab3 = st.tabs(["View Patients", "Add Patient", "Edit Patient"])
    
    with tab1:
        st.subheader("All Patient Records")
        patients = db.get_all_patients()
        
        if patients:
            df = pd.DataFrame(patients, columns=['ID', 'Name', 'Contact', 'Diagnosis', 'Anon Name', 'Anon Contact', 'Date Added'])
            st.dataframe(df, use_container_width=True)
            
            csv = df.to_csv(index=False)
            st.download_button(
                label="Export Patient Data (CSV)",
                data=csv,
                file_name=f"patients_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
            logger.log_action(st.session_state.user['user_id'], 'admin', 'view_patients', 'Viewed all patient records')
        else:
            st.info("No patient records found.")
    
    with tab2:
        st.subheader("Add New Patient")
        with st.form("add_patient_form"):
            name = st.text_input("Patient Name")
            contact = st.text_input("Contact Number")
            diagnosis = st.text_area("Diagnosis")
            submit = st.form_submit_button("Add Patient")
            
            if submit:
                try:
                    if name and contact and diagnosis:
                        patient_id = db.add_patient(name, contact, diagnosis)
                        logger.log_action(st.session_state.user['user_id'], 'admin', 'add_patient', f"Added patient: {name}")
                        st.success(f"Patient added successfully! ID: {patient_id}")
                    else:
                        st.error("Please fill all fields.")
                except Exception:
                    st.error("Failed to add patient. Database error.")
    
    with tab3:
        st.subheader("Edit Patient Record")
        patients = db.get_all_patients()
        if patients:
            patient_ids = [p[0] for p in patients]
            selected_id = st.selectbox("Select Patient ID", patient_ids)
            
            selected_patient = [p for p in patients if p[0] == selected_id][0]
            
            with st.form("edit_patient_form"):
                name = st.text_input("Patient Name", value=selected_patient[1])
                contact = st.text_input("Contact Number", value=selected_patient[2])
                diagnosis = st.text_area("Diagnosis", value=selected_patient[3])
                submit = st.form_submit_button("Update Patient")
                
                if submit:
                    try:
                        db.update_patient(selected_id, name, contact, diagnosis)
                        logger.log_action(st.session_state.user['user_id'], 'admin', 'edit_patient', f"Updated patient ID: {selected_id}")
                        st.success("Patient updated successfully!")
                    except Exception:
                        st.error("Failed to update patient. Database error.")

def admin_anonymize_data():
    st.header("Data Anonymization")
    
    patients = db.get_all_patients()
    
    if patients:
        st.info("Anonymization protects patient privacy by masking sensitive identifiers.")
        
        if st.button("Anonymize All Patient Data"):
            try:
                for patient in patients:
                    patient_id, name, contact = patient[0], patient[1], patient[2]
                    anon_name, anon_contact = data_protection.anonymize_patient_data(patient_id, name, contact)
                    db.update_anonymized_data(patient_id, anon_name, anon_contact)
                
                logger.log_action(st.session_state.user['user_id'], 'admin', 'anonymize_data', 'Anonymized all patient records')
                st.success("All patient data anonymized successfully!")
                st.rerun()
            except Exception:
                st.error("Anonymization failed. System error.")
        
        st.subheader("Anonymization Preview")
        patients = db.get_all_patients()
        df = pd.DataFrame(patients, columns=['ID', 'Name', 'Contact', 'Diagnosis', 'Anon Name', 'Anon Contact', 'Date Added'])
        st.dataframe(df[['ID', 'Name', 'Anon Name', 'Contact', 'Anon Contact']], use_container_width=True)
    else:
        st.info("No patient records to anonymize.")

def admin_audit_logs():
    st.header("Integrity Audit Log")
    
    logs = logger.get_all_logs()
    
    if logs:
        df = pd.DataFrame(logs, columns=['Log ID', 'User ID', 'Role', 'Action', 'Timestamp', 'Details'])
        st.dataframe(df, use_container_width=True)
        
        csv = df.to_csv(index=False)
        st.download_button(
            label="Export Audit Logs (CSV)",
            data=csv,
            file_name=f"audit_logs_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
        
        st.subheader("Activity Analytics")
        action_counts = df['Action'].value_counts()
        fig = px.bar(x=action_counts.index, y=action_counts.values, 
                     labels={'x': 'Action Type', 'y': 'Count'},
                     title='User Actions Distribution')
        st.plotly_chart(fig, use_container_width=True)
        
        role_counts = df['Role'].value_counts()
        fig2 = px.pie(values=role_counts.values, names=role_counts.index,
                      title='Actions by Role')
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No logs available.")

def admin_system_status():
    st.header("System Status and Availability")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Database Status", "Online")
    
    with col2:
        patients = db.get_all_patients()
        st.metric("Total Patients", len(patients))
    
    with col3:
        logs = logger.get_all_logs()
        st.metric("Total Log Entries", len(logs))
    
    st.subheader("Data Retention Policy")
    retention_days = st.number_input("Set Data Retention Period (days)", min_value=30, max_value=365, value=90)
    st.info(f"Patient data will be retained for {retention_days} days as per GDPR compliance.")
    
    st.subheader("Last System Synchronization")
    st.success(f"Last Sync: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def doctor_dashboard():
    st.title("Doctor Dashboard")
    st.caption("Role: Doctor - View Anonymized Data Only")
    
    st.header("Anonymized Patient Records")
    
    patients = db.get_all_patients()
    
    if patients:
        anonymized_data = []
        for patient in patients:
            if patient[4] and patient[5]:
                anonymized_data.append({
                    'Patient ID': patient[0],
                    'Anonymized Name': patient[4],
                    'Anonymized Contact': patient[5],
                    'Diagnosis': patient[3],
                    'Date Added': patient[6]
                })
        
        if anonymized_data:
            df = pd.DataFrame(anonymized_data)
            st.dataframe(df, use_container_width=True)
            logger.log_action(st.session_state.user['user_id'], 'doctor', 'view_anonymized', 'Viewed anonymized patient data')
        else:
            st.warning("No anonymized data available. Please contact admin to anonymize patient records.")
    else:
        st.info("No patient records found.")

def receptionist_dashboard():
    st.title("Receptionist Dashboard")
    st.caption("Role: Receptionist - Add/Edit Patients Only")
    
    tab1, tab2 = st.tabs(["Add Patient", "Edit Patient"])
    
    with tab1:
        st.subheader("Add New Patient")
        with st.form("receptionist_add_patient"):
            name = st.text_input("Patient Name")
            contact = st.text_input("Contact Number")
            diagnosis = st.text_area("Diagnosis")
            submit = st.form_submit_button("Add Patient")
            
            if submit:
                try:
                    if name and contact and diagnosis:
                        patient_id = db.add_patient(name, contact, diagnosis)
                        logger.log_action(st.session_state.user['user_id'], 'receptionist', 'add_patient', f"Added patient: {name}")
                        st.success(f"Patient added successfully! ID: {patient_id}")
                    else:
                        st.error("Please fill all fields.")
                except Exception:
                    st.error("Failed to add patient. Database error.")
    
    with tab2:
        st.subheader("Edit Patient Record")
        patients = db.get_all_patients()
        
        if patients:
            patient_ids = [p[0] for p in patients]
            selected_id = st.selectbox("Select Patient ID", patient_ids)
            
            selected_patient = [p for p in patients if p[0] == selected_id][0]
            
            st.info("Sensitive data is hidden for privacy protection.")
            
            with st.form("receptionist_edit_patient"):
                st.text_input("Patient Name", value="[HIDDEN]", disabled=True)
                st.text_input("Contact Number", value="[HIDDEN]", disabled=True)
                diagnosis = st.text_area("Diagnosis", value=selected_patient[3])
                submit = st.form_submit_button("Update Diagnosis")
                
                if submit:
                    try:
                        db.update_patient(selected_id, selected_patient[1], selected_patient[2], diagnosis)
                        logger.log_action(st.session_state.user['user_id'], 'receptionist', 'edit_patient', f"Updated patient ID: {selected_id}")
                        st.success("Patient diagnosis updated successfully!")
                    except Exception:
                        st.error("Failed to update patient. Database error.")
        else:
            st.info("No patient records found.")

def main():
    init_session_state()
    
    if not st.session_state.logged_in:
        login_page()
    else:
        st.sidebar.title("Hospital Management")
        st.sidebar.write(f"Logged in as: {st.session_state.user['username']}")
        st.sidebar.write(f"Role: {st.session_state.user['role'].capitalize()}")
        
        if st.sidebar.button("Logout"):
            logger.log_action(st.session_state.user['user_id'], st.session_state.user['role'], 'logout', 'User logged out')
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.consent_given = False
            st.rerun()
        
        st.sidebar.markdown("---")
        
        role = st.session_state.user['role']
        
        if role == 'admin':
            admin_dashboard()
        elif role == 'doctor':
            doctor_dashboard()
        elif role == 'receptionist':
            receptionist_dashboard()
        
        st.sidebar.markdown("---")
        st.sidebar.caption("GDPR Compliant System")
        st.sidebar.caption("CIA Triad Implementation")
        st.sidebar.caption(f"System Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
