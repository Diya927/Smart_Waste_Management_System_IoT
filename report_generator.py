import os
import csv
from datetime import datetime
from fpdf import FPDF

CSV_FILE_PATH = "data/bin_metrics_log.csv"
PDF_OUTPUT_PATH = "outputs/Waste_Bin_Monitoring_Report.pdf"

class IoTReportPDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.set_fill_color(30, 41, 59)  # Slate blue banner background
        self.set_text_color(255, 255, 255)
        self.cell(0, 12, "MUNICIPAL SMART WASTE MANAGEMENT REPORT", ln=True, align="C", fill=True)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Page {self.page_no()} | Smart Infrastructure Verification Engine", align="C")

def build_pdf_report():
    if not os.path.exists(CSV_FILE_PATH):
        print("⚠️ Error: 'data/bin_metrics_log.csv' not found. Run main.py first to log data!")
        return

    records = []
    with open(CSV_FILE_PATH, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(row)

    pdf = IoTReportPDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Metadata Overview Block
    pdf.set_font("Arial", "", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 6, f"Report Target: Automated Bin Cluster Performance Review", ln=True)
    pdf.cell(0, 6, f"Data Source Logs: Local Core File Engine Tracking", ln=True)
    pdf.cell(0, 6, f"Total Logged Sequences: {len(records)} Data Points", ln=True)
    pdf.ln(8)

    # Formal Table Headers
    pdf.set_font("Arial", "B", 10)
    pdf.set_fill_color(241, 245, 249)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(45, 8, " Timestamp", border=1, fill=True)
    pdf.cell(35, 8, " Distance (cm)", border=1, fill=True)
    pdf.cell(35, 8, " Fill Level (%)", border=1, fill=True)
    pdf.cell(35, 8, " Bin Status", border=1, fill=True)
    pdf.cell(40, 8, " Alert Status", border=1, fill=True, ln=True)

    # Insert log rows into table
    pdf.set_font("Arial", "", 9)
    for row in records:
        pdf.cell(45, 7, f" {row['timestamp']}", border=1)
        pdf.cell(35, 7, f" {row['distance_cm']} cm", border=1)
        pdf.cell(35, 7, f" {row['fill_percentage']}%", border=1)
        pdf.cell(35, 7, f" {row['status']}", border=1)
        pdf.cell(40, 7, f" {row['alert']}", border=1, ln=True)

    os.makedirs("outputs", exist_ok=True)
    pdf.output(PDF_OUTPUT_PATH)
    print(f" -> 📄 Report Compiled Successfully: Generated at '{PDF_OUTPUT_PATH}'")

if __name__ == "__main__":
    print("==============================================")
    print("MUNICIPAL DATA ANALYTICS & REPORT GENERATOR")
    print("==============================================\n")
    build_pdf_report()