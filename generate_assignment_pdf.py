from fpdf import FPDF

# -----------------------------
# 1. Create PDF Class
# -----------------------------
class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 14)
        self.cell(0, 10, "AI Development Workflow Assignment", ln=True, align="C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

# -----------------------------
# 2. Initialize PDF
# -----------------------------
pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font("Helvetica", size=11)

# -----------------------------
# 3. Assignment Content
# -----------------------------
content = [
    ("Part 1: Short Answer Questions (30 points)", """
1. Problem Definition (6 points)
- Hypothetical AI Problem: Predicting student dropout rates.
- Objectives:
  1. Identify at-risk students early.
  2. Reduce dropout rates through interventions.
  3. Provide insights to academic advisors.
- Stakeholders: University administrators, Academic advisors.
- KPI: F1-Score.

2. Data Collection & Preprocessing (8 points)
- Data Sources: Student info system, LMS activity logs.
- Potential Bias: Limited internet access skews engagement data.
- Preprocessing Steps: Handle missing values, normalize numeric data, encode categorical variables.

3. Model Development (8 points)
- Model: Random Forest (robust, interpretable).
- Data Split: 70% train, 15% validation, 15% test.
- Hyperparameters: n_estimators, max_depth.

4. Evaluation & Deployment (8 points)
- Metrics: Precision and Recall.
- Concept Drift: Monitor changes in student behavior.
- Deployment Challenge: Scalability during peak usage.
"""),

    ("Part 2: Case Study - Hospital Readmission Prediction (40 points)", """
Problem Scope
- Problem: Predict patient readmission risk within 30 days.
- Objectives: Identify high-risk patients, reduce costs, support clinicians.
- Stakeholders: Physicians, administrators, patients.

Data Strategy
- Data Sources: EHRs, demographic info.
- Ethical Concerns: Patient privacy, data bias.
- Preprocessing: Imputation, standardization, encoding, feature engineering.

Model Development
- Model: Logistic Regression.
- Confusion Matrix:
            Pred Readmit | Pred No Readmit
Actual Readmit     80     |       20
Actual No Readmit  30     |      170
- Precision: 0.727, Recall: 0.80.

Deployment
- Steps: Containerize, build API, integrate with EHR, secure access.
- Compliance: HIPAA, encryption, access logs.

Optimization
- Method: L2 regularization or early stopping.
"""),

    ("Part 3: Critical Thinking (20 points)", """
Ethics & Bias
- Biased data may underpredict risk for some patient groups.
- Mitigation: Rebalance data, fairness constraints.

Trade-offs
- Interpretability vs. Accuracy: Simple models preferred in healthcare.
- Limited Resources: Choose logistic regression over large neural nets.
"""),

    ("Part 4: Reflection & Workflow Diagram (10 points)", """
Reflection
- Most challenging: Data preprocessing due to messy real-world data.
- Improvement: Better feature engineering, continuous monitoring.

Workflow Diagram
Problem Definition -> Data Collection -> Preprocessing ->
Model Training -> Evaluation -> Deployment -> Monitoring -> (Iteration)
""")
]

# -----------------------------
# 4. Add content to PDF
# -----------------------------
for title, text in content:
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, title, ln=True)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 6, text)
    pdf.ln(2)

# -----------------------------
# 5. Save the file
# -----------------------------
pdf.output("AI_Development_Workflow_Assignment.pdf")
print("✅ PDF generated successfully: AI_Development_Workflow_Assignment.pdf")
