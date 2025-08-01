# Expense Management System

## 💡 Project Overview

This Expense Management System allows users to track, categorize, and analyze their daily expenses through an intuitive Streamlit interface powered by a robust FastAPI backend. It’s designed to help users gain financial insights and manage their budgets more effectively. The system supports expense entry, real-time analytics, and monthly summaries.

## 🚀 Features

- 📆 Add and update daily expenses
- 📊 Real-time analytics and monthly summaries
- 🔍 Category-wise breakdowns
- 🌐 RESTful API powered by FastAPI
- 🧪 Unit testing for backend endpoints



## 🧩 Project Structure

- **frontend/**: Contains the Streamlit application code.
- **backend/**: Contains the FastAPI backend server code.
- **tests/**: Contains the test cases for both frontend and backend.
- **requirements.txt**: Lists the required Python packages.
- **README.md**: Provides an overview and instructions for the project.

## 🖼️ Screenshots

### 📋 Expense Entry
![Expense Entry Form](screenshots/ss2.png)

### 📈 Analytics View
![Analytics_1](screenshots/ss1.png)

### 📆 Monthly Analytics View
![Analytics_Month](screenshots/ss4.png)

## 🛠 Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/expense-tracking-system.git
   cd expense-tracking-system
   ```
1. **Install dependencies:**:   
   ```commandline
    pip install -r requirements.txt
   ```
1. **Run the FastAPI server:**:   
   ```commandline
    uvicorn server.server:app --reload
   ```
1. **Run the Streamlit app:**:   
   ```commandline
    streamlit run frontend/app.py
   ```
   
## 🔌 API Endpoints (FastAPI)

| Method | Endpoint                  | Description                      |
|--------|---------------------------|----------------------------------|
| GET    | `/expenses/{date}`        | Get expenses for a specific date |
| POST   | `/expenses/{date}`        | Add/update expenses for a date   |
| POST   | `/analytics`              | Get summary between date range   |
| GET    | `/monthly_summary/`       | Get monthly grouped summary      |

## 🧪 Sample Use Case

1. Run the backend and frontend.
2. Use the form to enter sample data like:
   - Date: `2024-08-01`
   - Category: `Food`
   - Amount: `25.0`
3. Click **"Get Analytics"** to view summarized results.

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: FastAPI
- **Database**: MySQL Database
- **Testing**: Pytest

## 🙌 Credits & Resources

- This project was inspired by and built with guidance from the [Codebasics Python Bootcamp](https://codebasics.io/).
- Thanks to the community and tutorials that helped simplify complex concepts around Python, FastAPI, and Streamlit.

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or pull requests.