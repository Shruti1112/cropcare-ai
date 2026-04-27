from flask import Flask, render_template, request, redirect, session, send_file,url_for
import os, json
import numpy as np
import cv2
from datetime import datetime


from reportlab.lib.pagesizes import A4

from tensorflow.keras.models import load_model
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from werkzeug.security import generate_password_hash, check_password_hash

from db import get_db, init_db
from disease_info import disease_info   # disease dictionary
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from dotenv import load_dotenv

load_dotenv()


# --------------------------------------------------
# APP CONFIG
# --------------------------------------------------

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")
MODEL_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


# --------------------------------------------------
# INIT DATABASE
# --------------------------------------------------

init_db()

# --------------------------------------------------
# LOAD MODEL
# ---------------- LOAD MODEL + CLASS MAP ----------------

MODEL_PATH = "models/model.h5"
CLASS_PATH = "models/class_indices.json"


if not os.path.exists(MODEL_PATH):
    print("Downloading model...")

    import requests
    url = "https://drive.google.com/uc?export=download&id=1Ez6-jlHYs1Xu7iByLwU5-mDFkg-ofQOC"

    r = requests.get(url, timeout=30)
    with open(MODEL_PATH, "wb") as f:
        f.write(r.content)

    print("Model downloaded!")


if not os.path.exists(CLASS_PATH):
    print("Downloading class indices...")

    import requests
    url = "https://drive.google.com/uc?export=download&id=1FyeCnABh8qzbdKMRes9NiJrm8r0FPaen"

    r = requests.get(url)
    with open(CLASS_PATH, "wb") as f:
        f.write(r.content)

    print("Class indices downloaded!")


model = load_model(MODEL_PATH)


with open(CLASS_PATH, "r") as f:
    class_map = json.load(f)

idx2class = {v: k for k, v in class_map.items()}

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def save_disease_info(crop, language, disease_name, info):
    """Store disease info safely (no duplicates)"""
    con = get_db()
    cur = con.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO disease_info
        (crop, language, disease_name, symptoms, treatment, pesticides, source)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        crop,
        language,
        disease_name,
        info.get("symptoms", ""),
        info.get("treatment", ""),
        ", ".join(info.get("pesticides", [])),
        info.get("source", "")
    ))

    con.commit()
    con.close()


def save_prediction(user, crop, language, disease, confidence, image_path):
    con = get_db()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO predictions
        (user, crop, language, disease_name, confidence, image_path)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user, crop, language, disease, confidence, image_path))

    con.commit()
    con.close()


def save_report(user, file_name, file_path):
    con = get_db()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO reports (user, file_name, file_path)
        VALUES (?, ?, ?)
    """, (user, file_name, file_path))

    con.commit()
    con.close()


# ---------------- SEVERITY LOGIC ----------------

severity_map = {
    "Mild": {
        "English": "Mild",
        "Hindi": "हल्का",
        "Marathi": "सौम्य"
    },
    "Moderate": {
        "English": "Moderate",
        "Hindi": "मध्यम",
        "Marathi": "मध्यम"
    },
    "Severe": {
        "English": "Severe",
        "Hindi": "गंभीर",
        "Marathi": "गंभीर"
    }
}

def get_severity_level(confidence):
    if confidence < 60:
        return "Mild"
    elif confidence < 85:
        return "Moderate"
    else:
        return "Severe"



import requests

def get_weather(city="Pune"):
    api_key = os.getenv("API_KEY")

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        data = requests.get(url).json()
        

        return {
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "condition": data["weather"][0]["main"]
        }
    except Exception as e:
     print("Weather API Error:", e)
     return None



def generate_advice(disease, weather, language):
    advice_list = []

    if weather:
        if weather["humidity"] > 70:
            advice_list.append("High humidity → fungal risk.")

        if weather["temp"] > 30:
            advice_list.append("High temperature stress.")

    if "blight" in disease.lower():
        advice_list.append("Apply fungicide spray.")

    if not advice_list:
        advice_list.append("No major risk detected. Monitor crop regularly.")

    #
    translated = [translate(a, language) for a in advice_list]

    return " ".join(translated)


translation_map = {
    "Temperature": {
        "Hindi": "तापमान",
        "Marathi": "तापमान"
    },
    "Humidity": {
        "Hindi": "आर्द्रता",
        "Marathi": "आर्द्रता"
    },
    "High humidity → fungal risk.": {
        "Hindi": "उच्च आर्द्रता → फंगल रोग का खतरा।",
        "Marathi": "जास्त आर्द्रता → बुरशीजन्य रोगाचा धोका."
    },
    "High temperature stress.": {
        "Hindi": "उच्च तापमान से फसल पर तनाव।",
        "Marathi": "जास्त तापमानामुळे पिकावर ताण येतो."
    },
    "Apply fungicide spray.": {
        "Hindi": "फफूंदनाशक स्प्रे करें।",
        "Marathi": "बुरशीनाशक फवारणी करा."
    },
    "No major risk detected. Monitor crop regularly.": {
        "Hindi": "कोई बड़ा खतरा नहीं। नियमित निगरानी करें।",
        "Marathi": "कोणताही मोठा धोका नाही. नियमित निरीक्षण करा."
    },
    "Selected crop does not match image": {
    "Hindi": "चयनित फसल छवि से मेल नहीं खाती",
    "Marathi": "निवडलेले पीक प्रतिमेशी जुळत नाही"
    }
}

# ---------------- TRANSLATE FUNCTION ----------------

def translate(text, language):
    if language == "English":
        return text
    return translation_map.get(text, {}).get(language, text)


# ---------------- CONTEXT PROCESSOR ----------------

@app.context_processor
def utility_processor():
    return dict(translate=translate)

# --------------------------------------------------
# ROUTES
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("home.html", user=session.get("user"))

# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip()
        password = request.form["password"].strip()

        con = get_db()
        cur = con.cursor()
        cur.execute(
            "SELECT name, role, password FROM users WHERE email=?",
            (email,)
        )
        user = cur.fetchone()
        con.close()

        if not user or not check_password_hash(user["password"], password):
            return render_template("login.html", error="Invalid email or password")

        session["user"] = user["name"]
        session["role"] = user["role"]

        
        if user["role"] == "admin":
            return redirect(url_for("admin_panel"))

        
        return redirect(url_for("dashboard"))

    
    return render_template("login.html")



# ---------------- SIGNUP ----------------

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        try:
            con = get_db()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO users (name, email, password, role)
                VALUES (?, ?, ?, ?)
            """, (
                request.form["name"],
                request.form["email"],
                generate_password_hash(request.form["password"]),
                "user"
            ))

            con.commit()
            con.close()

            session["user"] = request.form["name"]
            session["role"] = "user"

            return redirect("/dashboard")

        except:
            return render_template("signup.html", error="Email already exists")

    return render_template("signup.html")

# ---------------- DASHBOARD ----------------

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect("/")

    crops = sorted({c.split("_")[0] for c in idx2class.values()})
    languages = ["English", "Hindi", "Marathi"]

    prediction_name = confidence = disease = predicted_crop = severity = None
    advice = None
    weather = None
    warning = None 
    if request.method == "POST":
        language = request.form["language"]
        file = request.files["image"]

        filename = datetime.now().strftime("%Y%m%d%H%M%S_") + file.filename
        image_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(image_path)

        # Image preprocessing
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, (224, 224))
        img = preprocess_input(img.astype("float32"))
        img = np.expand_dims(img, axis=0)

        try:
          preds = model.predict(img)[0]
        except Exception as e:
          print("Prediction error:", e)
          return render_template("dashboard.html", error="Prediction failed")
        idx = int(np.argmax(preds))

        prediction_name = idx2class[idx]
        predicted_crop = prediction_name.split("_")[0]
        confidence = round(float(preds[idx] * 100), 2)
        level = get_severity_level(confidence)
        severity = severity_map[level][language]
        # 🔹 Get user selected crop
        selected_crop = request.form["crop"]

        # 🔹 Validate mismatch
        if selected_crop.lower() != predicted_crop.lower():
            warning = translate("Selected crop does not match image", language)
        else:
            warning = None
        # 🔹 Weather
        weather = get_weather()

        # 🔹 Smart Advice 
        advice = generate_advice(prediction_name, weather, language)

        # Disease info
        disease = disease_info.get(prediction_name, {}).get(language, {
            "symptoms": "Information will be updated soon",
            "treatment": "Information will be updated soon",
            "pesticides": [],
            "source": ""
        })

        # Save to DB
        save_disease_info(predicted_crop, language, prediction_name, disease)
        save_prediction(
            session["user"],
            predicted_crop,
            language,
            prediction_name,
            confidence,
            image_path
        )

        session["last_disease"] = prediction_name
        session["last_confidence"] = confidence
        
    return render_template(
        "dashboard.html",
        user=session.get("user"),
        role=session.get("role"),
        crops=crops,
        languages=languages,
        prediction=prediction_name,
        confidence=confidence,
        disease=disease,
        crop=predicted_crop,
        severity=severity,
        weather=weather,
        advice=advice,
        warning=warning
    )

# ---------------- ADMIN PANEL ----------------
@app.route("/admin")
def admin_panel():
    if "user" not in session or session.get("role") != "admin":
        return redirect("/login")

    con = get_db()
    cur = con.cursor()

    # USERS
    cur.execute("SELECT id, name, email, role FROM users")
    users = cur.fetchall()

    # PREDICTIONS
    cur.execute("""
        SELECT id, user, crop, disease_name, confidence
        FROM predictions
        ORDER BY id DESC
    """)
    predictions = cur.fetchall()

    # REPORTS 
    cur.execute("""
        SELECT id, user, file_name, file_path, created_at
        FROM reports
        ORDER BY id DESC
    """)
    reports = cur.fetchall()

    con.close()

    return render_template(
        "admin.html",
        users=users,
        predictions=predictions,
        reports=reports
    )
#------admin can download report-------
@app.route("/admin/download_report/<int:report_id>")
def admin_download_report(report_id):
    if "user" not in session or session.get("role") != "admin":
        return redirect("/login")

    con = get_db()
    cur = con.cursor()

    cur.execute("SELECT file_path FROM reports WHERE id=?", (report_id,))
    report = cur.fetchone()
    con.close()

    if not report:
        return "Report not found", 404

    return send_file(report["file_path"], as_attachment=True)


# ---------------- REPORT DOWNLOAD ----------------

@app.route("/download_report")
def download_report():
    if "user" not in session:
        return redirect("/login")

    username = session["user"]
    disease = session.get('last_disease', 'N/A')
    confidence = session.get('last_confidence', 'N/A')

    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_name = f"{username}_report_{date_str}.pdf"
    file_path = os.path.join(REPORT_FOLDER, file_name)

    # Create document
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []

    # Title
    title = Paragraph("<b>CropCare AI - Disease Detection Report</b>", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 20))

    # User Info Table
    data = [
        ["User", username],
        ["Disease Detected", disease],
        ["Confidence", f"{confidence}%"],
        ["Date", datetime.now().strftime('%d-%m-%Y %H:%M')]
    ]

    table = Table(data, colWidths=[150, 300])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgreen),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('PADDING', (0, 0), (-1, -1), 10),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    # Recommendation Section
    recommendation = Paragraph(
        "<b>Recommendation:</b><br/>"
        "Apply suitable pesticide or consult an agriculture expert for better crop health.",
        styles['Normal']
    )

    elements.append(recommendation)
    elements.append(Spacer(1, 30))

    # Footer
    footer = Paragraph(
        "<i>Generated by CropCare AI System</i>",
        styles['Italic']
    )
    elements.append(footer)

    # Build PDF
    doc.build(elements)

    save_report(username, file_name, file_path)

    return send_file(file_path, as_attachment=True)



# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# --------------------------------------------------
# RUN APP
# --------------------------------------------------

if __name__ == "__main__":
     port = int(os.environ.get("PORT", 10000))
     app.run(host="0.0.0.0", port=port)
