from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

doc = SimpleDocTemplate("test_document.pdf", pagesize=letter)
styles = getSampleStyleSheet()
content = []

paragraphs = [
    "Company AI Policy Document",
    "1. Data Privacy Policy: All employee data must be encrypted at rest and in transit. "
    "Personal identifiable information (PII) should never be stored in AI training datasets. "
    "Data retention period is maximum 2 years unless legally required.",
    "2. AI Model Usage: Employees may use approved AI tools for productivity. "
    "Claude AI is the approved assistant for internal use. "
    "All AI-generated content must be reviewed by a human before publishing.",
    "3. Security Guidelines: API keys must never be committed to version control. "
    "All AI services must use OAuth2 authentication. "
    "Model endpoints must be behind VPN for internal services.",
    "4. MLOps Standards: All models must be versioned using MLflow. "
    "Model performance must be monitored with Prometheus and Grafana. "
    "Anomaly detection must trigger alerts when error rate exceeds 20%.",
    "5. Incident Response: If AI system anomaly detected, notify DevOps team within 15 minutes. "
    "All incidents must be logged in the incident management system. "
    "Post-incident review required within 48 hours.",
]

for para in paragraphs:
    content.append(Paragraph(para, styles["Normal"]))
    content.append(Paragraph("<br/><br/>", styles["Normal"]))

doc.build(content)
print("Test PDF created: test_document.pdf")
