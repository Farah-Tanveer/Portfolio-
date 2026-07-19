# Farah Tanveer | Frontend & Full Stack Developer Portfolio

A highly vibrant, premium portfolio designed to position myself as a developer who builds clean, functional interfaces and is expanding into full-stack territory. Designed with a stunning amber-to-rust glow aesthetic inspired by high-end brand strategists and creative agencies.

## 🚀 Key Features
- **Dynamic Vibrant Aesthetic**: Features fluid CSS gradient masks, warm ambient background glows, and high-end typography for a striking first impression.
- **Cinematic Project Carousel**: A custom horizontal-scrolling interface that cleanly displays case studies with deep glowing drop-shadows.
- **Live GitHub Stats**: A custom Flask backend route (`/api/stats`) fetches real-time contribution metrics directly from the GitHub API.
- **Interactive UI**: Custom micro-animations on cards, buttons, and scroll effects using Intersection Observers for clean fade-ins.

## 🛠️ Technology Stack
- **Backend**: Flask (Python)
- **Frontend**: Vanilla HTML5, Advanced CSS3 (Gradients, Masks, Custom Scrollbars), JavaScript (ES6+)
- **Deployment**: Render (configured via `render.yaml` Blueprint)

## 📂 Featured Projects
- **Beauty Bliss**: A high-end luxury e-commerce interface focusing on premium aesthetics and visual hierarchy.
- **Netra**: A network monitoring dashboard for real-time packet tracking and REST API integration.
- **SecurePass**: A security-focused tool for analyzing and validating password strength.
- **UrbanRide**: A structured relational database system modeled for digital car rental services.
- **Bank Management System**: A C++ console simulator demonstrating data persistence through binary file storage and dynamic arrays.
- **Examiner Appointment System**: A MongoDB-backed scheduling system prioritizing complex data modeling and conflict detection.

## 🏁 Deployment
This repository is completely ready to be deployed on **Render** via Infrastructure as Code.

1. Connect this repository to your Render dashboard.
2. Select **New Blueprint Instance** and point it to this repo.
3. Render will automatically read `render.yaml`, build the environment using `requirements.txt`, and start the app using `gunicorn` (as defined in the `Procfile`).
4. *(Optional)*: Inside `render.yaml`, there is a commented-out Cron Job. You can uncomment this to automatically ping your app every 14 minutes, preventing Render's free tier from spinning down your portfolio.

---
*Building clean, functional interfaces and expanding into full stack.*
