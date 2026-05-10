# 🚌 BusPass Cloud – Online Bus Pass Booking System

> A full-stack cloud-based bus ticketing web application built with **Python Flask**, **MongoDB Atlas**, and **Bootstrap 5**. Book bus tickets online, get digital QR-code passes, and manage bookings — all in the cloud.

---

## 📸 Screenshots

> _Add screenshots here after deployment_

| Home Page | Dashboard | Book Ticket | Digital QR Ticket | Admin Panel |
|-----------|-----------|-------------|-------------------|-------------|
| ![Home]() | ![Dashboard]() | ![Book]() | ![Ticket]() | ![Admin]() |

---

## ✨ Features

### 👤 Authentication
- User registration with email & password
- Secure login / logout
- Passwords hashed with **bcrypt** (Werkzeug)
- Session management via Flask-Login

### 🎫 Bus Ticket Booking
- Choose from 6 live bus routes
- Interactive seat map with real-time availability
- Prevents double-booking (seat conflict detection)
- Passenger name & age capture
- Fare auto-calculated per route

### 📱 Digital QR Ticket
- Unique Ticket ID generated per booking (e.g. `BUS-A3F2-2024`)
- **QR code** generated server-side with `qrcode` library
- Printable ticket page
- All tickets stored in MongoDB Atlas

### 🛡️ Admin Panel
- Secure admin-only dashboard
- View **all bookings** across all users
- **Delete** any booking
- Total stats: tickets, users, confirmed bookings

### ☁️ Cloud Ready
- MongoDB Atlas for cloud database
- Environment variables via `.env`
- Render deployment support
- `Procfile` + `requirements.txt` included

---

## 🗂️ Project Structure

```
bus_pass_system/
├── app.py                  # Flask app factory, blueprint registration
├── requirements.txt        # Python dependencies
├── Procfile                # Render/Heroku deployment command
├── .env.example            # Environment variable template
├── .gitignore
│
├── models/
│   ├── __init__.py
│   ├── user.py             # User model + Flask-Login integration
│   └── ticket.py           # Ticket model, CRUD helpers, bus route data
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py      # /auth/register, /auth/login, /auth/logout
│   ├── main_routes.py      # /, /dashboard
│   ├── ticket_routes.py    # /tickets/book, /tickets/my-tickets, /tickets/view/<id>
│   └── admin_routes.py     # /admin/, /admin/delete/<id>, /admin/setup
│
├── templates/
│   ├── base.html           # Base layout (navbar, flash messages, footer)
│   ├── index.html          # Landing page
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html      # User dashboard
│   ├── book_ticket.html    # Booking form with interactive seat map
│   ├── view_ticket.html    # Digital QR ticket
│   ├── my_tickets.html     # All user tickets
│   ├── admin_dashboard.html
│   └── admin_setup.html
│
└── static/
    ├── css/style.css       # Full design system
    └── js/main.js          # Frontend scripts
```

---

## 🛠️ Technologies Used

| Layer      | Technology           |
|------------|----------------------|
| Backend    | Python 3.10+, Flask 3 |
| Database   | MongoDB Atlas (pymongo) |
| Auth       | Flask-Login, Werkzeug |
| QR Code    | qrcode + Pillow      |
| Frontend   | Bootstrap 5, HTML5, CSS3, JS |
| Fonts      | Syne + DM Sans (Google Fonts) |
| Deployment | Render, Gunicorn     |
| Env Config | python-dotenv        |

---

## 🚀 Local Setup Instructions

### Prerequisites
- Python 3.10 or higher
- A MongoDB Atlas account (free tier is fine)
- Git

### Step 1 – Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/bus-pass-system.git
cd bus-pass-system
```

### Step 2 – Create & Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 – Configure Environment Variables

```bash
cp .env.example .env
```

Open `.env` and fill in:
```
SECRET_KEY=your-random-secret-key
MONGO_URI=mongodb+srv://username:password@cluster0.xxxx.mongodb.net/bus_pass_db
FLASK_DEBUG=True
```

### Step 5 – Run the App

```bash
python app.py
```

Open your browser: **http://127.0.0.1:5000**

### Step 6 – Create Admin Account

Visit: **http://127.0.0.1:5000/admin/setup**
Fill in username, email, and password.
> ⚠️ Remove or protect this route after first use in production!

---

## 🍃 MongoDB Atlas Setup Guide

1. **Create a free account** at [mongodb.com/atlas](https://www.mongodb.com/atlas)

2. **Create a new project** → click **"Build a Database"** → choose **Free (M0) tier**

3. **Choose a cloud provider & region** → click **"Create"**

4. **Create a database user**:
   - Go to **Database Access** → **Add New Database User**
   - Choose **Password authentication**
   - Note your username and password

5. **Allow network access**:
   - Go to **Network Access** → **Add IP Address**
   - For development: click **"Allow Access from Anywhere"** (0.0.0.0/0)
   - For production: add your server's specific IP

6. **Get your connection string**:
   - Go to **Database** → **Connect** → **Connect your application**
   - Copy the connection string, replace `<password>` with your actual password
   - Paste into your `.env` as `MONGO_URI`

7. The app automatically creates the `bus_pass_db` database and collections (`users`, `tickets`) on first use.

---

## 🌐 Render Deployment Guide

### Step 1 – Push to GitHub (see section below)

### Step 2 – Create a Render Account
- Sign up at [render.com](https://render.com)

### Step 3 – Create a New Web Service
1. Dashboard → **"New +"** → **"Web Service"**
2. Connect your GitHub repository
3. Configure:
   - **Name**: `bus-pass-system`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### Step 4 – Add Environment Variables
In your Render service → **Environment** tab → add:

| Key | Value |
|-----|-------|
| `SECRET_KEY` | your-secure-random-key |
| `MONGO_URI` | your-mongodb-atlas-uri |
| `FLASK_DEBUG` | `False` |

### Step 5 – Deploy
Click **"Create Web Service"**. Render will build and deploy automatically.

Your app will be live at: `https://bus-pass-system.onrender.com`

---

## 📤 GitHub Upload Instructions

```bash
# Step 1: Initialize git in project folder
cd bus_pass_system
git init

# Step 2: Add all files
git add .

# Step 3: First commit
git commit -m "Initial commit: BusPass Cloud Flask app"

# Step 4: Create a new repo on GitHub (github.com → New repository)
# Then connect and push:
git remote add origin https://github.com/YOUR_USERNAME/bus-pass-system.git
git branch -M main
git push -u origin main
```

> ⚠️ Make sure `.env` is listed in `.gitignore` — never push your secrets to GitHub!

---

## 🔑 Default Routes

| URL | Description | Auth |
|-----|-------------|------|
| `/` | Landing page | Public |
| `/auth/register` | Register | Public |
| `/auth/login` | Login | Public |
| `/auth/logout` | Logout | Logged in |
| `/dashboard` | User dashboard | Logged in |
| `/tickets/book` | Book a ticket | Logged in |
| `/tickets/my-tickets` | All my tickets | Logged in |
| `/tickets/view/<id>` | View QR ticket | Logged in |
| `/admin/` | Admin dashboard | Admin only |
| `/admin/setup` | Create admin | One-time use |

---

## 📋 MongoDB Collections

### `users`
```json
{
  "_id": ObjectId,
  "username": "john",
  "email": "john@example.com",
  "password": "<bcrypt hash>",
  "is_admin": false
}
```

### `tickets`
```json
{
  "_id": ObjectId,
  "ticket_id": "BUS-A3F2-2024",
  "user_id": "<user ObjectId string>",
  "username": "john",
  "passenger_name": "John Doe",
  "passenger_age": 25,
  "bus_number": "BUS-101",
  "seat_number": 12,
  "from_location": "Karachi",
  "to_location": "Hyderabad",
  "travel_date": "2024-12-25",
  "fare": 350,
  "booked_at": ISODate,
  "status": "confirmed"
}
```

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

Built with ❤️ using Flask + MongoDB Atlas.
Perfect for internship submissions and LinkedIn portfolio projects.

---

> ⭐ If this project helped you, give it a star on GitHub!
