# 📁 Smart File Organizer

A simple, fast, web-based file organizer built with **Python & Flask**. Drop in your files, and it automatically sorts them into category folders (Documents, Images, Media, etc.) based on file extension — all processed **client-side**, so your files never actually leave your browser.

🔗 **Live Demo:** [smart-file-organizer-1y9g.onrender.com](https://smart-file-organizer-1y9g.onrender.com)

---

## ✨ Features

- 🖱️ **Drag & drop** or click-to-browse file upload
- 🧠 **Automatic categorization** based on file extension
- 📂 Organizes files into clear categories:
  - **Documents** — `.pdf`, `.doc`, `.docx`, `.txt`, `.xlsx`, `.pptx`
  - **Images** — `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`
  - **Videos** — `.mp4`, `.mov`, `.avi`, `.mkv`, `.wmv`, `.flv`
  - **Music** — `.mp3`, `.wav`, `.aac`, `.flac`, `.m4a`
  - **Archives** — `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
  - **Code** — `.py`, `.js`, `.html`, `.css`, `.java`, `.cpp`, `.c`
  - **Executables** — `.exe`, `.msi`, `.dmg`, `.pkg`
  - **Others** — anything that doesn't match a known type
- 🌗 **Light / Dark mode** toggle
- 🔒 **Privacy-friendly** — your files stay private, only metadata is processed
- ⚡ Clean, minimal, responsive UI

---

<img width="1868" height="900" alt="Screenshot 2026-01-06 161521" src="https://github.com/user-attachments/assets/4cfd865e-1279-45b2-9645-9ec9e8175d20" />

---

<img width="1892" height="907" alt="Screenshot 2026-01-06 170105" src="https://github.com/user-attachments/assets/f1400a3e-90f3-4fe9-b6d4-f3bb5500013c" />

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Server | Gunicorn |
| Frontend | HTML, CSS, JavaScript |
| Deployment | Render |

---

## 📦 Installation & Local Setup

1. **Clone the repository**
```bash
   git clone https://github.com/shaktipy/Smart-File-Organizer.git
   cd Smart-File-Organizer
```

2. **Create a virtual environment (recommended)**
```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Run the app**
```bash
   python app.py
```

5. Open your browser and visit:
http://localhost:5000

---

## 🚀 Deployment

This app is deployed on **Render** using Gunicorn as the production server.

Example Render start command:
```bash
gunicorn app:app
```

---

## 📂 Project Structure
Smart-File-Organizer/

├── templates/

│   ├── index.html        # Landing page

│   └── organize.html     # File upload & organization page

├── app.py                # Flask application & routes

├── requirements.txt      # Python dependencies

└── README.md

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Renders the home page |
| `/organize` | GET | Renders the file upload/organize page |
| `/api/file-info` | POST | Accepts uploaded files, returns metadata + categorization |
| `/api/get-categories` | GET | Returns the supported file categories and extensions |
| `/api/health` | GET | Health check endpoint |

**Limits:**
- Max file size: 100 MB per file
- Max total upload size: 500 MB

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 👤 Author

**Shakti Vardhan Singh**

Built as part of a Flask learning journey 🚀

---

## 📄 License

This project currently has no license specified. Feel free to open an issue if you'd like to add one.
