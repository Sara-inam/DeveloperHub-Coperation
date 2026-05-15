# 🩺 Health Assistant AI Chatbot

A modern health information chatbot powered by AI that provides health guidance and medical information through a conversational interface. Built with Python Flask backend and vanilla JavaScript frontend.

##  Features

- **AI-Powered Responses**: Leverages OpenAI's language models to provide accurate health information
- **Safety Filtering**: Built-in input and output validation to ensure responsible health advice
- **User-Friendly Interface**: Clean and intuitive web interface for seamless interaction
- **Real-time Chat**: Instant responses to health-related queries
- **CORS Enabled**: Secure cross-origin requests between frontend and backend
- **Environment Configuration**: Secure handling of API keys via environment variables

##  Project Structure

```
health-chatbot/
├── backend/                    # Python Flask backend
│   ├── app.py                 # Main Flask application
│   ├── llm.py                 # LLM integration and response generation
│   ├── safety.py              # Input/output safety validation
│   ├── list_models.py         # Model listing utility
│   ├── requirements.txt        # Python dependencies
│   ├── .env                   # Environment variables (create this)
│   └── venv/                  # Virtual environment
│
├── frontend/                   # Web interface
│   ├── index.html             # Main HTML structure
│   ├── style.css              # Styling
│   └── script.js              # Client-side JavaScript
│
└── README.md                  # Project documentation
```

##  Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js and npm (optional, for frontend development)
- OpenAI API key
- Git

### Backend Setup

1. **Navigate to the backend directory**
   ```bash
   cd backend
   ```

2. **Create a Python virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a `.env` file** in the backend directory
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

6. **Run the Flask server**
   ```bash
   python app.py
   ```
   
   The server will start on `http://localhost:5000`

### Frontend Setup

1. **Open frontend in browser**
   - Simply open `frontend/index.html` in your web browser, or
   - Use a local server for better development experience:
     ```bash
     python -m http.server 8000
     ```
   - Then visit `http://localhost:8000/frontend/`

##  Usage

1. Open the chatbot interface in your browser
2. Type your health-related question in the input field
3. Click "Send" or press Enter to submit
4. The AI assistant will provide a response within seconds
5. Continue the conversation as needed

##  Safety Features

The chatbot includes built-in safety mechanisms:

- **Input Validation** (`safety.py`): Checks user input for potentially harmful queries
- **Output Filtering** (`safety.py`): Validates and sanitizes AI responses before displaying
- **Safety Message**: Displays a warning for unsupported health topics that require professional consultation

##  API Endpoints

### POST `/chat`

Send a message to the chatbot and receive a response.

**Request:**
```json
{
  "message": "What are the symptoms of flu?"
}
```

**Response:**
```json
{
  "response": "The common symptoms of flu include fever, cough, body aches..."
}
```

**Safety Response:**
```json
{
  "response": " This type of question is not supported for safety reasons. Please consult a professional."
}
```

##  Dependencies

### Backend
- **Flask** - Web framework for Python
- **Flask-CORS** - Cross-Origin Resource Sharing support
- **OpenAI** - API client for GPT models
- **python-dotenv** - Environment variable management

### Frontend
- Vanilla HTML5
- CSS3
- JavaScript (ES6+)

##  Configuration

### Environment Variables

Create a `.env` file in the `backend/` directory:

```env
OPENAI_API_KEY=your_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
```

##  Code Overview

### `backend/app.py`
Main Flask application that:
- Defines the `/chat` endpoint
- Handles POST requests with user messages
- Applies safety checks to inputs
- Gets responses from the LLM
- Sanitizes outputs before returning

### `backend/llm.py`
Handles AI response generation:
- Connects to OpenAI API
- Processes user queries
- Returns contextual health information

### `backend/safety.py`
Implements safety mechanisms:
- `is_safe_input()` - Validates user input
- `safe_output()` - Filters AI responses

### `frontend/script.js`
Client-side logic:
- Sends user messages to backend
- Displays chat messages
- Handles user interactions

##  Important Notes

- **Medical Disclaimer**: This chatbot provides general health information only and should not be used as a substitute for professional medical advice, diagnosis, or treatment.
- **API Costs**: Using the OpenAI API will incur charges. Monitor your usage on the OpenAI dashboard.
- **Rate Limiting**: Implement rate limiting in production to prevent abuse.

##  Contributing

Contributions are welcome! Please feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests

##  License

This project is open source and available under the MIT License.

##  Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check that virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that port 5000 is not in use

### Frontend can't connect to backend
- Ensure backend server is running on `http://localhost:5000`
- Check browser console for CORS errors
- Verify Flask-CORS is properly configured

### No response from chatbot
- Check API key in `.env` file
- Verify OpenAI API credits/limits
- Check network connectivity
- Review backend logs for errors

##  Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the code comments
3. Create an issue on the repository

---

**Last Updated**: May 2026
**Version**: 1.0.0