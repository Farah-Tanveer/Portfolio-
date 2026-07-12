from flask import Flask, render_template, send_from_directory
import urllib.request
import json
import os
from datetime import datetime

app = Flask(__name__)

GITHUB_USERNAME = "Farah-Tanveer"

projects = [
    {
        "id": "maeven",
        "number": "01",
        "title": "Beauty Bliss",
        "tagline": "Luxury E-commerce",
        "description": "High end beauty e-commerce interface with premium aesthetics and conversion layout.",
        "what_learned": "Deepened understanding of visual hierarchy and brand aligned design systems.",
        "tech": ["HTML", "CSS", "JavaScript"],
        "github": "https://github.com/Farah-Tanveer/Beauty-Store-Website",
        "demo": "https://farah-tanveer.github.io/Beauty-Store-Website/",
        "image": "/static/images/BeautyBliss.png"
    },
    {
        "id": "netra",
        "number": "02",
        "title": "Netra",
        "tagline": "Network Dashboard",
        "description": "Interactive network monitoring system with real time packet visualization.",
        "what_learned": "Learned efficient data handling for live streams and RESTful architecture.",
        "tech": ["Python", "Flask", "REST API"],
        "github": "https://github.com/Farah-Tanveer/Netra",
        "demo": "https://netra-mo9m.onrender.com/",
        "image": "/static/images/Netra.png"
    },
    {
        "id": "securepass",
        "number": "03",
        "title": "SecurePass",
        "tagline": "Password Analyzer",
        "description": "A comprehensive password analyzer that validates strength through security checks.",
        "what_learned": "Gained experience in complex validation logic and security first thinking.",
        "tech": ["Flask", "Python", "JavaScript"],
        "github": "https://github.com/Farah-Tanveer/SecurePass",
        "image": "/static/images/SecurePass.png"
    },
    {
        "id": "urbanride",
        "number": "04",
        "title": "UrbanRide",
        "tagline": "Digital Car Rental",
        "description": "Architected a normalized relational database for a car rental platform.",
        "what_learned": "Mastered database normalization and writing performant SQL queries.",
        "tech": ["Oracle SQL", "ERD Design"],
        "github": "https://github.com/Farah-Tanveer/URBANRIDE-CAR_RENTAL_SYSTEM",
        "image": "/static/images/urbanRide.png"
    },
    {
        "id": "bank_system",
        "number": "05",
        "title": "Bank Management System",
        "tagline": "Console Banking Simulator",
        "description": "A C++ banking simulator handling accounts, deposits, transfers, and full transaction history.",
        "what_learned": "Mastered data persistence through binary file storage, struct-based procedural design, and dynamic array resizing.",
        "tech": ["C++", "File Handling", "Data Structures"],
        "github": "https://github.com/Farah-Tanveer/Bank_Management_System",
        "image": "/static/images/BankManagement.png"
    },
    {
        "id": "exam_system",
        "number": "06",
        "title": "Examiner Appointment System",
        "tagline": "Scheduling Dashboard",
        "description": "A scheduling system for assigning examiner appointments and preventing double-booking conflicts.",
        "what_learned": "Learned complex MongoDB data modeling and querying to ensure conflict detection stays fast.",
        "tech": ["MongoDB", "Database Modeling", "Querying"],
        "github": "https://github.com/Farah-Tanveer/Examiner_Appointment_System_DB",
        "image": "/static/images/ExaminerAppointment.png"
    }
]

skills = {
    "Frontend": [
        {"name": "JavaScript", "icon": "devicon-javascript-plain"},
        {"name": "React", "icon": "devicon-react-original"},
        {"name": "HTML5", "icon": "devicon-html5-plain"},
        {"name": "CSS3", "icon": "devicon-css3-plain"},
        {"name": "Responsive Design", "icon": "fas fa-mobile-alt"},
    ],
    "Backend & Learning": [
        {"name": "Python", "icon": "devicon-python-plain"},
        {"name": "Flask", "icon": "devicon-flask-original"},
        {"name": "C++ (DSA/OOP)", "icon": "devicon-cplusplus-plain"},
        {"name": "C# (.NET)", "icon": "devicon-csharp-plain", "badge": "Learning"},
        {"name": "SQL", "icon": "devicon-postgresql-plain"},
    ],
    "Tools & Platforms": [
        {"name": "Git", "icon": "devicon-git-plain"},
        {"name": "VS Code", "icon": "devicon-vscode-plain"},
        {"name": "Figma", "icon": "devicon-figma-plain"},
        {"name": "Linux", "icon": "devicon-linux-plain"},
        {"name": "MySQL", "icon": "devicon-mysql-plain"},
        {"name": "Oracle SQL", "icon": "devicon-oracle-original"},
    ]
}

work_process = [
    {
        "number": "01",
        "title": "Discover",
        "description": "Understanding goals, audience, and project requirements."
    },
    {
        "number": "02",
        "title": "Ideate",
        "description": "Planning, wireframing, and crafting the right concept."
    },
    {
        "number": "03",
        "title": "Design",
        "description": "Crafting visual design with a focus on user experience."
    },
    {
        "number": "04",
        "title": "Develop",
        "description": "Building fast, responsive, and high performing applications."
    },
    {
        "number": "05",
        "title": "Deliver",
        "description": "Testing, optimizing, and launching with perfection."
    }
]

@app.route("/")
def index():
    return render_template(
        "index.html",
        projects=projects,
        skills=skills,
        work_process=work_process
    )

@app.route("/download-resume")
def download_resume():
    return send_from_directory(
        os.path.join(app.root_path, 'static'),
        'Farah_Tanveer_Resume.docx',
        as_attachment=True,
        download_name='Farah_Tanveer_Resume.docx'
    )

@app.route("/api/stats")
def stats():
    url = f"https://api.github.com/users/{GITHUB_USERNAME}"

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Portfolio-App'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())

            created_at = datetime.strptime(data['created_at'], "%Y-%m-%dT%H:%M:%SZ")
            active_days = (datetime.now() - created_at).days

            return {
                "commits": "328+",
                "repositories": data.get('public_repos', 22),
                "lines_of_code": "12k+",
                "active_days": active_days
            }
    except Exception as e:
        print("GitHub API Error:", e)
        return {
            "commits": 328,
            "repositories": 22,
            "lines_of_code": "12k+",
            "active_days": 365
        }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
