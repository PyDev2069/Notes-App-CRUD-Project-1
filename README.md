# Boilerplate ReactJS + Flask

A full-stack boilerplate application featuring a React frontend powered by Vite and a lightweight Flask backend API.

---

## 📁 Project Structure

```text
BOILERPLATE REACTJS FLASK
├── backend/
│   ├── routes/          # API endpoints and logic
│   ├── app.py           # Flask entry point
│   ├── database.db      # SQLite database file
│   ├── database.py      # Database connection & setup
│   ├── requirements.txt # Python dependencies
│   └── schema.sql       # Database table definitions
└── frontend/
    ├── src/
    │   ├── components/  # Reusable UI elements
    │   ├── context/     # Global state management
    │   ├── hooks/       # Custom React hooks
    │   ├── pages/       # Route-level components
    │   ├── utils/       # Helper functions
    │   ├── App.jsx      # Main application component
    │   ├── index.css    # Global styles
    │   └── main.jsx     # Frontend entry point
    ├── index.html
    ├── package.json     # Node dependencies and scripts
    └── vite.config.js   # Vite configuration
```

---

## 🚀 Getting Started

### Prerequisites
* Python 3.8+
* Node.js (v18+ recommended)
* npm or yarn

---

### 🐍 Backend Setup (Flask)

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   * **Windows:**
     ```bash
     python -m venv venv
     .\venv\Scripts\activate
     ```
   * **macOS/Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database:**
   *(Ensure your `database.py` script initializes tables from `schema.sql`)*
   ```bash
   python database.py
   ```

5. **Run the Flask server:**
   ```bash
   python app.py
   ```
   The backend will typically run on `http://127.0.0.1:5000`.

---

### ⚛️ Frontend Setup (React + Vite)

1. **Open a new terminal window and navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install the dependencies:**
   ```bash
   npm install
   ```

3. **Start the Vite development server:**
   ```bash
   npm run dev
   ```
   The frontend will typically run on `http://localhost:5173`.

---

## 🌐 API Integration & Proxy

To avoid CORS errors during local development, a proxy configuration is recommended inside `vite.config.js`:

```javascript
// Example proxy configuration in vite.config.js
export default defineConfig({
  server: {
    proxy: {
      '/api': 'http://127.0.0.1:5000',
    },
  },
})
```

---

## 🛠️ Tech Stack

* **Frontend:** React, Vite, CSS Modules
* **Backend:** Flask, Python
* **Database:** SQLite3
