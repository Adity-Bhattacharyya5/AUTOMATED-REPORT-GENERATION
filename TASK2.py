import csv
from fpdf import FPDF
import statistics
import os

# Step 1: Read data from 'data.csv'
def read_data():
    filename = "data.csv"

    # Check if file exists
    if not os.path.exists(filename):
        print("❌ Error: 'data.csv' not found in the current directory.")
        print("Please make sure 'data.csv' is in the same folder as this script.")
        exit()

    data = []
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                row['Score'] = int(row['Score'])
                data.append(row)
            except ValueError:
                print(f"⚠️ Skipping invalid row: {row}")
    return data

# Step 2: Analyze the data
def analyze_data(data):
    scores = [row['Score'] for row in data]
    avg_score = round(statistics.mean(scores), 2)
    highest = max(data, key=lambda x: x['Score'])
    lowest = min(data, key=lambda x: x['Score'])
    return avg_score, highest, lowest

# Step 3: Generate a formatted PDF report
def generate_pdf(data, avg, high, low):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", "B", 18)
    pdf.cell(200, 10, "Automated Performance Report", ln=True, align="C")
    pdf.ln(10)

    # Summary
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 8, f"Average Score: {avg}", ln=True)
    pdf.cell(200, 8, f"Highest Scorer: {high['Name']} ({high['Department']}) - {high['Score']}", ln=True)
    pdf.cell(200, 8, f"Lowest Scorer: {low['Name']} ({low['Department']}) - {low['Score']}", ln=True)
    pdf.ln(10)

    # Detailed Table
    pdf.set_font("Arial", "B", 14)
    pdf.cell(200, 8, "Detailed Results:", ln=True)
    pdf.ln(5)

    pdf.set_font("Arial", size=12)
    for row in data:
        pdf.cell(200, 8, f"{row['Name']} ({row['Department']}) - {row['Score']}", ln=True)

    pdf.output("report.pdf")
    print("✅ PDF report generated successfully: report.pdf")

# Step 4: Main Execution
if __name__ == "__main__":
    data = read_data()
    if not data:
        print("❌ No valid data found in data.csv")
    else:
        avg, high, low = analyze_data(data)
        generate_pdf(data, avg, high, low)
