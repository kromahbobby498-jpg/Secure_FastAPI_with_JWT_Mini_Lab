# Secure FastAPI Backend and Streamlit Dashboard for IGS Data

Welcome to the **IGS Dashboard** project! This is a full-stack, secure data application designed to load, secure, and visualize neighborhood-level social and economic insights using the **Mastercard Inclusive Growth Score (IGS)** dataset for 10 California census tracts.

This project features a secure **FastAPI backend** protected by JWT (JSON Web Token) authentication, an interactive **Streamlit dashboard** for data visualization, and automated unit tests using **pytest**.

---

### Features

- **Secure API Backend**: Built with FastAPI, utilizing JWT tokens to protect endpoints.
- **Data Engineering**: Automatically loads and sanitizes IGS census tract data into a local SQLite database using SQLAlchemy and `nh3`.
- **Interactive Dashboard**: A beautiful Streamlit frontend featuring data tables, filters, and scatter plots comparing "Inclusion vs. Growth".
- **Robust Testing**: Automated unit tests to verify login success, unauthorized access blocks, and authorized data retrieval.
- **Ethical AI Design**: Built-in considerations for data privacy, bias mitigation, and transparency.

---

## Project Structure

```text
igs-dashboard/
├── dashboard.py       # Streamlit dashboard (Frontend)
├── main.py            # FastAPI backend with JWT authentication
├── database.py        # SQLite database setup and data importer
├── igs_data.csv       # Mastercard IGS dataset (10 Census Tracts)
├── requirements.txt   # Python dependencies
├── .env               # Environment variables (JWT Secret & Algorithm)
├── .gitignore         # Prevents sensitive files from being pushed to GitHub
└── tests/
    ├── __init__.py
    └── test_api.py    # Unit tests for API endpoints


Installation and Setup
Follow these simple steps to get the project running locally on your machine:

1. Clone the Repository
bash
git clone https://github.com/kromahbobby498-jpg/Secure_FastAPI_with_JWT_Mini_Lab.git
cd Secure_FastAPI_with_JWT_Mini_Lab

2. Set Up a Virtual Environment (Recommended)
bash
python -m venv .venv
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate

3. Install Dependencies
bash
pip install -r requirements.txt

4. Configure Environment Variables
Create a file named .env in the root directory and add your secret key configuration:

env
JWT_SECRET_KEY=your-super-secure-secret-key-123
JWT_ALGORITHM=HS256

5. Initialize the Database
Run the database script to import the CSV data into your local SQLite database:

bash
python database.py

 How to Run the Application
To run the full stack, you will need to start both the backend API and the Streamlit frontend.

Step 1: Start the FastAPI Backend
In your terminal, run:

bash
uvicorn main.py:app --reload --port 8000

You can view the interactive API documentation (Swagger UI) at: http://127.0.0.1:8000/docs

Step 2: Start the Streamlit Dashboard
Open a new terminal tab/window, activate your virtual environment, and run:

bash
streamlit run dashboard.py

Your browser will automatically open the dashboard at http://localhost:8501.

 Demo Login Credentials:

Username: admin
Password: securepassword123
 Running Unit Tests
To run the automated test suite and generate your test report, run the following command:

bash
pytest tests/ -v --junitxml=pytest_report.xml

Ethical Considerations
This project implements several key data ethics practices:

Bias Mitigation: Acknowledges potential underrepresentation of transient populations in low-income tracts.
Privacy Protection: Uses aggregated, anonymized data and implements HTML sanitization (nh3) to prevent XSS attacks.
Transparency: Includes clear documentation of data sources and methodology.
yaml


