from fpdf import FPDF
from datetime import datetime

class HealthReport(FPDF):
    def header(self):
        self.image('https://img.icons8.com/color/48/000000/medical-doctor.png', 10, 8, 12)
        self.set_font('Arial', 'B', 15)
        self.cell(80)
        self.cell(30, 10, 'MediLink - Personal Health Summary', 0, 0, 'C')
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()} | Generated on {datetime.now().strftime("%Y-%m-%d %H:%M")}', 0, 0, 'C')

def create_health_pdf(vitals_df, meds_df, symptoms_df):
    pdf = HealthReport()
    pdf.add_page()
    
    # User Info Section
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Patient Data Summary:', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 10, f'Period Tracked: {vitals_df["date"].min()} to {vitals_df["date"].max()}', 0, 1)
    
    # Vitals Section
    pdf.ln(5)
    pdf.set_font('Arial', 'B', 11)
    pdf.set_fill_color(240, 240, 240)
    pdf.cell(0, 10, 'Latest Vitals History', 0, 1, 'L', 1)
    pdf.set_font('Arial', 'B', 9)
    # Table Header
    pdf.cell(40, 8, 'Date', 1)
    pdf.cell(30, 8, 'Systolic', 1)
    pdf.cell(30, 8, 'Diastolic', 1)
    pdf.cell(30, 8, 'Pulse', 1)
    pdf.cell(30, 8, 'Weight', 1)
    pdf.ln()
    
    pdf.set_font('Arial', '', 9)
    for index, row in vitals_df.head(10).iterrows():
        pdf.cell(40, 8, str(row['date']), 1)
        pdf.cell(30, 8, str(int(row['systolic'])), 1)
        pdf.cell(30, 8, str(int(row['diastolic'])), 1)
        pdf.cell(30, 8, str(int(row['heart_rate'])), 1)
        pdf.cell(30, 8, str(row['weight']), 1)
        pdf.ln()

    # Medications Section
    pdf.ln(10)
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 10, 'Active Medications Schedule', 0, 1, 'L', 1)
    pdf.set_font('Arial', '', 10)
    if not meds_df.empty:
        for idx, row in meds_df.iterrows():
            pdf.cell(0, 8, f"- {row['name']} ({row['dosage']}): {row['frequency']} at {row['time']}", 0, 1)
    else:
        pdf.cell(0, 8, "No active medications logged.", 0, 1)

    # Symptom Section
    pdf.ln(5)
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 10, 'Recent Symptoms Log', 0, 1, 'L', 1)
    pdf.set_font('Arial', '', 10)
    if not symptoms_df.empty:
        for idx, row in symptoms_df.head(5).iterrows():
            pdf.cell(0, 8, f"{row['date']}: {row['symptom']} (Severity: {row['severity']}/10) - {row['notes']}", 0, 1)

    return pdf.output(dest='S').encode('latin-1')
