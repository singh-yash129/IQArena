# 🧠 IQArena (Quiz Master)

![Flask](https://img.shields.io/badge/Backend-Flask-blue?logo=flask)
![Vue.js](https://img.shields.io/badge/Frontend-Vue.js-green?logo=vue.js)
![Redis](https://img.shields.io/badge/Cache-Redis-red?logo=redis)
![Celery](https://img.shields.io/badge/Worker-Celery-brightgreen?logo=celery)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Build-Passing-brightgreen)

---

## 🔍 Overview

**IQArena (Quiz Master)** is a full-stack, secure, and scalable quiz management system designed for both **students** and **administrators**.  
It combines **Flask**, **Vue.js**, **Redis**, and **Celery** to deliver a modern platform for quizzes, analytics, and gamified learning.

---

## ✨ Features

### 👩‍🎓 User Features
- 🔐 **Secure Authentication**
  - Email/password login with **OTP-based registration**
  - **Multi-Factor Authentication (MFA)**
  - **Social Login (OAuth2)** via:
    - Google
    - LinkedIn
    - GitHub
    - Facebook
- 🔄 Password reset via OTP
- 🏆 Badges, leaderboards, and progress tracking
- 📊 Performance and analytics dashboard
- 🔔 In-app notifications
- ⚡ **Redis caching** for faster quiz loads and analytics

> **✨ Can be downloaded as an app!**

### 🧑‍💼 Admin Features
- Create/manage **subjects**, **quizzes**, **chapters**, and **questions**
- Track **user performance** and **quiz statistics**
- Manage **badges**, **notifications**, and **analytics**
- View **platform traffic and engagement** metrics

---

## 🧠 Tech Stack

| Layer           | Technology                                                      |
|-----------------|-----------------------------------------------------------------|
| **Frontend**    | Vue.js, HTML5, CSS3                                             |
| **Backend**     | Flask (Python)                                                  |
| **Database**    | SQLite                                                          |
| **Task Queue**  | Celery                                                          |
| **Caching**     | Redis                                                           |
| **Authentication** | Flask-JWT-Extended, Flask-Bcrypt, Flask-Mail, PyOTP, OAuthlib|
| **Social Login**| Google, LinkedIn, GitHub, Facebook                              |
| **Testing**     | Pytest                                                          |
| **Deployment**  | Gunicorn + Nginx                                                |

---

## 🧩 Project Structure

```
IQArena/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── tasks/
│   │   ├── utils/       # OTP, MFA, OAuth, mail helpers
│   │   ├── config.py
│   │   ├── extensions.py
│   │   └── init.py
│   ├── tests/
│   └── IQArena.db       # Database (SQLite)
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── views/
│   │   ├── router/
│   │   └── store/
│   └── package.json
└── requirements.txt
```
---

## 🚀 Running the Application

### ▶️ Start Redis

Start the Redis server (used for caching and Celery background tasks):

```bash
sudo service redis-server start
# or
sudo systemctl start redis
```

### ▶️ Start Celery Workers

Run Celery Worker and Beat Scheduler in separate terminals:

```bash
# Start Celery Worker
celery -A backend.app.celery worker --pool=prefork --loglevel=info

# Start Celery Beat Scheduler
celery -A backend.app.celery beat --loglevel=info
```

💡 **Tip:**  
Use `--pool=solo` for debugging mode to run tasks sequentially.

```bash
celery -A backend.app.celery worker --pool=solo --loglevel=info
```

### ▶️ Start Flask Backend

Run the Flask backend API server:

```bash
python -m backend.app
```

The backend runs at:  
🌐 http://127.0.0.1:5000

### 💻 Start Frontend

In a new terminal window, start the Vue.js frontend:

```bash
cd frontend
npm install
npm run serve
```

The frontend runs at:  
🌐 http://localhost:8080

---

## 🛠️ Build and Debug Instructions

- To build the frontend for production, run:
  ```bash
  npx run build
  ```
  After building, start the backend with:
  ```bash
  python -m backend.app
  ```

- For debugging the frontend, use:
  ```bash
  npx vue-cli-service serve
  ```

- **Database:** SQLite is used for persistent storage.

---

