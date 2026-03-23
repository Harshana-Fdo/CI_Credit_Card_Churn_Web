Credit Card Churn Prediction Web Application
This repository contains a machine learning web application designed to predict the likelihood of credit card customers churning (leaving the service). By analyzing customer demographics and transaction behavior, the model helps financial institutions identify at-risk customers and implement retention strategies.

🚀 Features
Predictive Modeling: Uses a trained machine learning model to classify users as "Likely to Churn" or "Loyal."

Interactive UI: A clean, user-friendly web interface for inputting customer data.

Real-time Results: Instant predictions based on input features like transaction frequency, credit limit, and age.

🛠️ Technology Stack
Frontend: HTML, CSS (integrated via index.html)

Backend: Python, Flask (managed via app.py)

Machine Learning: Scikit-learn, Pandas, NumPy (Models stored in the /model directory)

Deployment: Ready for deployment on platforms like Heroku or Render.

📂 Project Structure
Bash
├── model/            # Contains the serialized machine learning model (.pkl)
├── __pycache__/      # Python cache files
├── app.py            # Main Flask application script
├── index.html        # Main landing page and input form
├── requirements.txt  # Project dependencies
└── README.md         # Project documentation
⚙️ Installation & Setup
Clone the repository:

Bash
git clone https://github.com/Harshana-Fdo/CI_Credit_Card_Churn_Web.git
cd CI_Credit_Card_Churn_Web
Create a virtual environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Run the application:

Bash
python app.py
The app will be accessible at http://127.0.0.1:5000/

📊 Key Indicators for Churn
The model specifically looks at critical features such as:

Total Transaction Count & Amount

Utilization Ratio

Customer Age and Gender

Income Category
