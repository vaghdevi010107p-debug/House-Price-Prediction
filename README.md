🏠 House Price Prediction

A machine learning-based web application built using Python, Streamlit, and Scikit-learn to predict estimated house prices based on property details such as area, number of bedrooms, bathrooms, location, house age, and floor number.

The application also provides interactive visualizations, model evaluation metrics, and dataset downloads.

🚀 Features
House Price Prediction: Predict estimated house prices in Indian Rupees (₹).
User Input: Enter property details through an interactive interface.
Machine Learning Model: Uses Linear Regression for price prediction.
Data Preprocessing:
Missing numerical values handled using median imputation.
Missing categorical values handled using most-frequent imputation.
Location converted using One-Hot Encoding.
Model Evaluation: Displays R² Score and Mean Absolute Error (MAE).
Data Visualization:
House price distribution.
Average price by location.
Area vs. house price scatter plot.
Dataset Preview: Displays the first 20 dataset records.
Download Dataset: Download the dataset as a CSV file.
🛠️ Technologies Used
Python
Streamlit
Pandas
Scikit-learn
NumPy
Linear Regression
Matplotlib / Streamlit Charts
📂 Project Structure
text
House-Price-Prediction/
│
├── app.py
├── house_price_data.csv
├── README.md
└── requirements.txt

📋 Dataset Information

The application uses house_price_data.csv as its input dataset.

The dataset should contain the following columns:

Column Name	Description
Area_sqft	House area in square feet
Bedrooms	Number of bedrooms
Bathrooms	Number of bathrooms
Age_years	Age of the house in years
Floor	Floor number
Location	Location of the property
Price_INR	Actual house price in Indian Rupees (target variable)
⚙️ Installation and Setup
1. Clone the Repository
bash
git clone https://github.com/your-username/house-price-prediction.git

2. Navigate to the Project Folder
bash
cd house-price-prediction

3. Install Required Libraries
bash
pip install -r requirements.txt


Alternatively, install the dependencies manually:

bash
pip install streamlit pandas scikit-learn

4. Run the Application
bash
streamlit run app.py

5. Open in Browser

After running the command, Streamlit will provide a local URL:

text
http://localhost:8501


Open this URL in your browser to use the application.

🤖 Machine Learning Workflow
Load the house price dataset using Pandas.
Separate input features (X) and target variable (y).
Handle missing numerical and categorical values.
Apply One-Hot Encoding to the Location column.
Split the dataset into training and testing sets (80:20).
Train the Linear Regression model.
Evaluate model performance using R² Score and MAE.
Predict house prices based on user-provided details.
📊 Model Evaluation

The application evaluates the model using:

R² Score: Measures how well the model explains variations in house prices. A higher score generally indicates a better fit.
Mean Absolute Error (MAE): Measures the average absolute difference between actual and predicted house prices.
💡 How to Use
Launch the Streamlit application.
Enter the house area in square feet.
Select the number of bedrooms and bathrooms.
Choose the property location.
Enter the house age and floor number.
Click Predict House Price.
View the estimated price and interactive visualizations.
⚠️ Disclaimer

This project is developed for educational and learning purposes.

The predicted house prices are estimates based on the supplied dataset and Linear Regression model. They should not be considered actual property valuations or used as the sole basis for real estate investment decisions.

🔮 Future Improvements
Implement advanced machine learning algorithms such as Random Forest and XGBoost.
Improve prediction accuracy using larger real-world datasets.
Add more interactive visualizations.
Deploy the application online.
Add location-based price analysis.
👨‍💻 Author

Paraselli Vaghdevi
GitHub: [vaghdevi010107p-debug](https://github.com/vaghdevi010107p-debug)


