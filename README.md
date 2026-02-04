# 🎟️ Book Your Show — Full-Stack Movie Ticket Booking Platform

**Book Your Show** is a **full-stack, production-ready movie ticket booking web application** inspired by real-world platforms like BookMyShow.
It delivers an **end-to-end booking experience** — from city selection to seat recommendation and downloadable tickets — built with **Flask, SQLite, and modern UI design**.

The project demonstrates **backend architecture**, **database modeling**, **UI/UX thinking**, and **real-world deployment** skills.

---

## 🚀 Live Demo

🔗 **Deployed Application (Render)**
👉 [https://book-your-show-nugh.onrender.com/cities](https://book-your-show-nugh.onrender.com/cities)

---

## 🖥️ Application UI

<table align="center">
  <tr>
    <td align="center">
      <b>Cities</b><br>
      <img src="assets/ui_cities.png" width="350">
    </td>
    <td align="center">
      <b>Theatres</b><br>
      <img src="assets/ui_theatres.png" width="350">
    </td>
  </tr>
  <tr>
    <td align="center">
      <b>Movies</b><br>
      <img src="assets/ui_movies.png" width="350">
    </td>
    <td align="center">
      <b>Shows</b><br>
      <img src="assets/ui_shows.png" width="350">
    </td>
  </tr>
  <tr>
    <td align="center">
      <b>Seat Selection</b><br>
      <img src="assets/ui_seats.png" width="350">
    </td>
    <td align="center">
      <b>Ticket</b><br>
      <img src="assets/ui_ticket.png" width="350">
    </td>
  </tr>
  <tr>
    <td align="center">
      <b>Login</b><br>
      <img src="assets/ui_login.png" width="350">
    </td>
    <td align="center">
      <b>My Bookings</b><br>
      <img src="assets/ui_my_bookings.png" width="350">
    </td>
  </tr>
</table>

---

## ✨ Key Features

### 🎬 Core Booking Flow

* City → Theatre → Movie → Show → Seat → Ticket
* Realistic multi-theatre & multi-movie setup
* Date & time based shows

### 💺 Smart Seat Selection

* **Auto-recommended best seats**
* Max 5 seats per booking
* Dynamic pricing by seat zone
* Real-time booked seat locking

### 🎟️ Ticket System

* Beautiful **cinematic ticket card**
* Downloadable ticket image
* Poster + show details included

### 👤 User System

* Signup & Login with validation
* Session-based authentication
* Personalized **My Bookings** dashboard
* Booking cancellation support

### 🎨 UI / UX

* Clean card-based layout
* Cinematic dark accents
* Smooth hover & selection animations
* Responsive design

---

## 🧠 Smart Seat Recommendation Logic

Seats are auto-suggested using a **priority-based heuristic**:

* Preferred rows (A–D)
* Center-aligned seats
* Avoids already booked seats
* Falls back gracefully if unavailable

This simulates **real-world “Best Available Seats” logic**.

---

## 🏗️ Tech Stack

### Backend

* **Python**
* **Flask (Blueprint-based architecture)**
* **SQLite**
* Session-based authentication

### Frontend

* **HTML5 / CSS3**
* Vanilla JavaScript
* Inline animation & interaction logic

### Deployment

* **Render**
* **Gunicorn**
* GitHub-based CI deployment

---

## 📂 Project Structure

```
Book_Your_Show/
│
├── app/
│   ├── main.py              # Flask app factory
│   ├── config.py
│   ├── db/                  # Database & seed scripts
│   ├── models/              # Business logic
│   ├── routes/              # Flask Blueprints
│   ├── static/              # CSS & images
│   └── templates/           # Jinja2 templates
│
├── assets/                  # README screenshots
├── requirements.txt
└── README.md
```

---

## ⚙️ Local Setup

```bash
git clone https://github.com/KondetiAravind/Book-Your-Show.git
cd Book-Your-Show

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python -m app.main
```

Open:

```
http://127.0.0.1:5000/cities
```

---

## 🌐 Deployment Details

* **Platform**: Render
* **Server**: Gunicorn
* **Database**: SQLite (seeded on startup)
* **CI/CD**: Auto-deploy from GitHub `main` branch

The app is **publicly accessible** and **resume-ready**.

---

## 🎯 Key Highlights (Resume Ready)

* Full-stack web application with real-world booking flow
* Modular Flask architecture using Blueprints
* Dynamic seat recommendation & pricing logic
* UI-focused ticket generation & downloads
* Production deployment on Render
* Clean, scalable codebase

---

## 🧑‍🎓 Academic & Professional Context

This project demonstrates:

* Backend system design
* Database schema planning
* User authentication flows
* UI/UX decision making
* Deployment troubleshooting & production readiness

---

## 👤 Author

**Kondeti Aravind**
4th Year Dual Degree (CSE)
Indian Institute of Technology Bhubaneswar

🔗 GitHub: [https://github.com/KondetiAravind](https://github.com/KondetiAravind)

---

## 📜 License

This project is intended for **educational purposes**.

---
