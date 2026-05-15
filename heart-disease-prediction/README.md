#  Heart Disease Prediction System

A web-based application that uses machine learning to predict the risk of heart disease based on medical parameters. The system combines a Flask backend API with an interactive web frontend.

##  Features

- **Medical Data Input**: Collect 13 key medical parameters from users
- **ML-Powered Predictions**: Uses logistic regression model for heart disease risk assessment
- **Risk Scoring**: Provides both risk classification (High/Low) and probability percentage
- **User-Friendly Interface**: Clean, responsive web interface for easy data entry
- **Real-time Processing**: Instant predictions with CORS-enabled API
- **Data Scaling**: Automatic feature scaling for accurate model predictions

##  Project Structure

```
heart-disease-prediction/
├── backend/
│   ├── app.py                          # Flask API server
│   ├── data/
│   │   └── heart.csv                   # Training dataset
│   ├── models/
│   │   ├── logistic_model.pkl          # Trained logistic regression model
│   │   ├── decision_tree_model.pkl     # Alternative decision tree model
│   │   └── scaler.pkl                  # Feature scaler for data normalization
│   └── venv/                           # Python virtual environment
├── frontend/
│   ├── index.html                      # Main HTML structure
│   ├── style.css                       # Styling and layout
│   └── script.js                       # Client-side logic and API calls
└── README.md                           # This file
```

##  Technology Stack

### Backend
- **Python 3.x**
- **Flask** - Web framework for REST API
- **Flask-CORS** - Cross-origin resource sharing support
- **Scikit-learn** - Machine learning model training and prediction
- **Joblib** - Model serialization and loading
- **NumPy** - Numerical computing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling and responsiveness
- **JavaScript (Vanilla)** - Client-side interactivity and API communication

##  Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- Modern web browser

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # OR
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install flask flask-cors numpy joblib scikit-learn
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **No additional installation required** - Just serve the files through a web server

##  Running the Application

### Start the Backend API

```bash
cd backend
python app.py
```

The API will start at `http://localhost:5000`

**Available endpoints:**
- `GET /` - Health check
- `POST /predict` - Get heart disease prediction

### Start the Frontend

Open `frontend/index.html` in your web browser, or serve it with:

```bash
# Using Python's built-in server
cd frontend
python -m http.server 8000

# Then navigate to http://localhost:8000
```

##  Medical Parameters

The system requires 13 medical parameters for prediction:

| Parameter | Description | Input Type |
|-----------|-------------|-----------|
| **age** | Patient age in years | Number |
| **sex** | Gender (1=Male, 0=Female) | Dropdown |
| **cp** | Chest pain type (0-3) | Dropdown |
| **trestbps** | Resting blood pressure (mm Hg) | Number |
| **chol** | Serum cholesterol level (mg/dL) | Number |
| **fbs** | Fasting blood sugar (0=Normal, 1=High) | Dropdown |
| **restecg** | Resting ECG results (0-2) | Dropdown |
| **thalch** | Maximum heart rate achieved (bpm) | Number |
| **exang** | Exercise induced angina (0=No, 1=Yes) | Dropdown |
| **oldpeak** | ST depression induced by exercise | Number |
| **slope** | Slope of ST segment (0-2) | Dropdown |
| **ca** | Number of major vessels blocked (0-3) | Dropdown |
| **thal** | Thalassemia type (1-3) | Dropdown |

##  How Predictions Work

1. User enters medical data through the web form
2. Frontend validates and sends data to backend API
3. Backend receives POST request at `/predict` endpoint
4. Features are scaled using the pre-trained scaler
5. Logistic regression model makes prediction
6. Probability score is calculated
7. Result (High Risk/Low Risk + percentage) is returned to frontend
8. Frontend displays the result to user

##  Model Information

- **Model Type**: Logistic Regression (Primary), Decision Tree (Alternative)
- **Training Data**: Heart disease dataset (13 features, binary classification)
- **Prediction Output**: 
  - Classification: "High Risk" or "Low Risk"
  - Probability: Percentage likelihood (0-100%)

##  Important Disclaimer

**This application is for educational purposes only.** It should NOT be used for:
- Medical diagnosis or treatment decisions
- Replacing professional medical advice
- Emergency medical situations

Always consult qualified healthcare professionals for medical concerns.

##  Security Notes

- The application includes CORS headers to allow cross-origin requests
- Input validation is performed on the backend
- Models are pre-trained and loaded at startup

##  API Request/Response Example

**Request:**
```json
POST /predict
Content-Type: application/json

{
  "age": 45,
  "sex": 1,
  "cp": 1,
  "trestbps": 120,
  "chol": 250,
  "fbs": 0,
  "restecg": 0,
  "thalch": 150,
  "exang": 0,
  "oldpeak": 1.2,
  "slope": 1,
  "ca": 0,
  "thal": 2
}
```

**Response:**
```json
{
  "prediction": "Low Risk",
  "probability": 25.45
}
```

##  Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 already in use | Change port in `app.py`: `app.run(port=5001)` |
| CORS errors | Ensure Flask-CORS is installed: `pip install flask-cors` |
| Model not found | Verify `models/` directory exists with `.pkl` files |
| Frontend can't reach API | Check backend is running and update API URL in `script.js` |

##  Future Enhancements

- Add more ML models (Random Forest, SVM, Neural Networks)
- Implement model comparison dashboard
- Add data visualization for results
- Create patient history tracking
- Implement user authentication
- Deploy to cloud platform

##  Developer Notes

- Backend uses debug mode - disable for production
- Models are trained offline and loaded at startup
- Frontend uses vanilla JavaScript (no frameworks)
- Supports modern browsers (Chrome, Firefox, Safari, Edge)

##  License

This project is open source and available for educational use.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests

---

**Last Updated:** 2026
**Version:** 1.0
