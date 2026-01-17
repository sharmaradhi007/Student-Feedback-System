# 🚀 Quick Start Guide - Student Feedback System

## ⚡ Getting Started in 3 Steps

### Step 1: Open Terminal/Command Prompt
```bash
# Navigate to the project folder
cd "C:\Users\sharm\OneDrive\Desktop\fEEDBACK MANAGMENT SYSTEM"
```

### Step 2: Run the Application
```bash
python app.py
```

You should see:
```
============================================================
  Student Feedback System - Running on Port 8000
============================================================

  🌐 Open your browser and go to:
     http://localhost:8000

  📝 Student Portal: http://localhost:8000/student
  👨‍💼 Admin Portal: http://localhost:8000/admin

  Press Ctrl+C to stop the server
============================================================
```

### Step 3: Open Your Browser
- **Home Page**: http://localhost:8000/
- **Submit Feedback**: http://localhost:8000/student
- **Admin Dashboard**: http://localhost:8000/admin

---

## 📋 Features Overview

### 🎓 Student Features
- ✅ Select subject and faculty
- ✅ Give star rating (1-5)
- ✅ Write detailed comments
- ✅ Option for anonymous feedback
- ✅ Real-time form validation

### 👨‍💼 Admin Features
- ✅ View all feedbacks
- ✅ Filter by subject or faculty
- ✅ See performance statistics
- ✅ Analyze trends
- ✅ Delete feedbacks

---

## 📊 Project Files

| File | Purpose |
|------|---------|
| `app.py` | Main web server and API |
| `data_handler.py` | Data storage management |
| `feedback_module.py` | Feedback logic and validation |
| `admin_module.py` | Admin analytics |
| `templates/index.html` | Home page |
| `templates/student.html` | Student form |
| `templates/admin.html` | Admin dashboard |
| `static/style.css` | Styling |
| `data/feedbacks.json` | Feedback data (auto-created) |
| `data/config.json` | Configuration (auto-created) |

---

## 🎨 UI Customization

Edit `data/config.json` to change:
```json
{
  "subjects": ["Add", "Your", "Subjects"],
  "faculties": ["Add", "Faculty", "Names"],
  "rating_scale": 5
}
```

---

## 📝 Example Feedback Data

After submitting feedback, it's stored in `data/feedbacks.json`:
```json
{
  "id": 1,
  "subject": "Mathematics",
  "faculty": "Dr. Smith",
  "rating": 5,
  "comment": "Great teaching method!",
  "name": "John Doe",
  "is_anonymous": false,
  "timestamp": "2026-01-16 10:30:45"
}
```

---

## 🛠️ Troubleshooting

### Port Already in Use
If port 8000 is in use, modify `app.py` line (last line):
```python
run_server(port=8001)  # Use different port
```

### Python Not Found
Make sure Python is installed and in PATH:
```bash
python --version
```

### Permission Denied
Run terminal as Administrator or check file permissions

### Import Error
All modules are built-in. No installation needed!

---

## 📱 Device Support

- ✅ Desktop (Windows, Mac, Linux)
- ✅ Tablet
- ✅ Mobile phones
- ✅ All modern browsers

---

## 💡 Tips

1. **First Time?** Start with the home page to understand the system
2. **Student Role** - Test the feedback form on `/student`
3. **Admin Role** - View analytics on `/admin`
4. **Data Backup** - Keep copies of `data/feedbacks.json`
5. **Fresh Start** - Delete `data/feedbacks.json` to reset

---

## 🎯 What You Can Do

### As a Student
1. Go to `/student`
2. Select a subject and faculty
3. Rate the experience (click stars)
4. Add comments (optional)
5. Submit (anonymous or named)

### As an Admin
1. Go to `/admin`
2. Click "Dashboard" to see statistics
3. View all feedbacks with details
4. Use "Filter" to search by subject/faculty
5. Check "Analytics" for detailed insights

---

## 📧 Questions?

Refer to `README.md` for complete documentation

---

**Enjoy using the Student Feedback System!** 🎉
