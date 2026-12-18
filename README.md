✈️ Airline Passenger Satisfaction Prediction Using Machine Learning

📌 Project Overview

This project focuses on predicting airline passenger satisfaction using Machine Learning techniques.

The system analyzes passenger demographics, travel details, flight information, and airline service ratings to identify whether a passenger is satisfied or dissatisfied.

The project uses data preprocessing, Exploratory Data Analysis (EDA), and classification algorithms to understand customer experiences and predict satisfaction.

The main objective is to help airlines understand passenger expectations and improve service quality.

🛠️ Technologies Used

- Python - Programming language
- Pandas - Data manipulation and analysis
- NumPy - Numerical computations
- Matplotlib - Data visualization
- Seaborn - Statistical visualization
- Scikit-learn - Machine Learning algorithms
- Jupyter Notebook - Development environment
- Google Colab - Cloud-based notebook environment
- Git & GitHub - Version control and project hosting

📂 Dataset

The project uses an Airline Passenger Satisfaction dataset containing approximately 129,880 passenger records.

The dataset includes passenger details, travel information, service ratings, and flight delay information.

Important Features

- Gender
- Customer Type
- Age
- Type of Travel
- Class
- Flight Distance
- Inflight Wi-Fi Service
- Food and Drink
- Seat Comfort
- Inflight Entertainment
- Cleanliness
- Departure Delay in Minutes
- Arrival Delay in Minutes

Target Variable

Satisfaction

The target variable contains two categories:

- Satisfied
- Dissatisfied

🧹 Data Cleaning

The dataset was inspected and cleaned before applying Machine Learning algorithms.

Data Cleaning Steps

- Checked for missing values.
- Identified duplicate records.
- Handled missing values in the dataset.
- Removed unnecessary columns where appropriate.
- Converted categorical features into numerical format.
- Prepared the dataset for model training.

The missing values in the Arrival Delay in Minutes column were handled during preprocessing.

🤖 Machine Learning Models

This project follows a Supervised Machine Learning Classification approach.

The objective is to classify passengers based on their satisfaction levels.

The general classification workflow includes:

1. Logistic Regression
2. Random Forest Classifier
3. Decision Tree Classifier

Keep only the algorithms that you actually implemented in your notebook.

📊 Model Performance

Model performance is evaluated using standard classification metrics.

Metric|  standard of measurement or evaluation 
Accuracy| Overall correct predictions
Precision| Correct positive predictions
Recall| Ability to identify positive cases
F1-Score| Balance between precision and recall

Model Comparison

Add your actual model evaluation results below:

Model| Accuracy
Logistic Regression| 0.8821
Random Forest| 0.4928
Decision Tree| 0.865

The best-performing model can be selected based on its evaluation results.

📁 Project Structure

Airline-Customer-Satisfaction-Prediction/
│
├── notebooks/
│   └── Airline passanger satisfaction prediction.ipynb
│
├── data/
│   ├── Airline passanger satisfaction prediction.csv
│   └── Airline passanger satisfaction prediction data.xlsx
│
├── images/
│   └── Airline passager satisfaction dashboard.jpeg
│
├── documentation/
│   └── Airline passanger satisfaction project documentation
│
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/Ajithpasare/Airline-Passenger-Satisfaction-Prediction.git

2. Navigate to the Project Folder

cd Airline-Passenger-Satisfaction-Prediction

3. Create a Virtual Environment

python -m venv venv

4. Activate the Virtual Environment

Windows:

venv\Scripts\activate

5. Install Required Libraries

pip install -r requirements.txt

If requirements.txt is not available, install the libraries using:

pip install pandas numpy matplotlib seaborn scikit-learn jupyter

▶️ Run the Project

Open Jupyter Notebook

jupyter notebook

Execute the Notebook

1. Open the Airline Passenger Satisfaction notebook.
2. Load the dataset.
3. Execute the data cleaning steps.
4. Perform Exploratory Data Analysis.
5. Train the Machine Learning models.
6. Evaluate the model performance.
7. Generate passenger satisfaction predictions.

You can also run the notebook directly using Google Colab.

🎯 Prediction Output

The trained classification model predicts the satisfaction level of airline passengers.

Example Output:

Passenger Satisfaction Prediction

Prediction: Satisfied

Possible prediction categories:

- Satisfied
- Dissatisfied

The prediction depends on the passenger information and features provided to the model.

⚠️ Important Note

This project is developed for academic and educational purposes.

It demonstrates the practical application of Data Science, Data Analysis, and Machine Learning in the airline industry.

The prediction results depend on dataset quality, preprocessing techniques, and model performance.

👩‍💻 Author

Airline Customer satisfaction Prediction - Internship Prohect

🚀 Future Enhancements

- Develop a user-friendly web application.
- Integrate the model with Flask.
- Build an interactive passenger satisfaction dashboard.
- Improve prediction performance through model optimization.
- Provide real-time passenger satisfaction analysis.

🏷️ Repository Topics

"Python" "Machine-Learning" "Data-Science" "Airline-Passenger-Satisfaction" "Data-Analysis" "EDA" "Classification" "Scikit-Learn"
