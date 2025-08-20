# HemoQueen - Advanced Hemoglobin Testing Platform

HemoQueen is an AI-powered hemoglobin testing platform that uses computer vision to analyze fingernail images and predict hemoglobin levels. The platform also includes blood donation management, user profiles, and an intelligent chatbot.

## Features

### 🔬 AI-Powered Hemoglobin Testing
- **Fingernail Analysis**: Upload or capture fingernail images for hemoglobin estimation
- **Color-Based Prediction**: Advanced algorithm analyzes color variations to predict hemoglobin levels
- **Real-time Results**: Get instant results with confidence scores and health suggestions
- **Test History**: Track your hemoglobin levels over time

### 🩸 Blood Donation Management
- **Request Blood**: Create blood donation requests with urgency levels
- **Donor Registration**: Register as a blood donor with availability preferences
- **Matching System**: Connect donors with recipients based on blood type and location
- **Real-time Updates**: Track request and donation status

### 👤 User Management
- **Secure Authentication**: Login/registration system with JWT tokens
- **User Profiles**: Manage personal information and preferences
- **Test History**: View all past hemoglobin tests
- **Health Statistics**: Track your health metrics over time

### 🤖 Intelligent Chatbot
- **Health Assistant**: Get answers to health-related questions
- **Hemoglobin Education**: Learn about hemoglobin levels and blood health
- **Dietary Advice**: Receive personalized nutrition recommendations
- **Symptom Guidance**: Understand symptoms and when to seek medical help

## Technology Stack

### Backend
- **Python Flask**: RESTful API server
- **SQLAlchemy**: Database ORM
- **SQLite**: Database (can be upgraded to PostgreSQL/MySQL)
- **JWT**: Authentication tokens
- **OpenCV & PIL**: Image processing
- **NumPy & TensorFlow**: AI/ML processing
- **Transformers**: Chatbot functionality

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **JavaScript (ES6+)**: Interactive functionality
- **Font Awesome**: Icons
- **Google Fonts**: Typography

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hemoqueen
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your-secret-key-here
   FLASK_ENV=development
   ```

5. **Initialize database**
   ```bash
   python app.py
   ```
   This will create the SQLite database with all required tables.

6. **Start the backend server**
   ```bash
   python app.py
   ```
   The server will run on `http://localhost:5000`

### Frontend Setup

1. **Open the application**
   - Navigate to the project directory
   - Open `login.html` in your web browser
   - Or start with `hq1.html` for the main application

2. **Register/Login**
   - Create a new account or login with existing credentials
   - The system will automatically redirect you to the main application

## Usage Guide

### Getting Started

1. **Registration/Login**
   - Visit `login.html`
   - Create a new account or login
   - You'll be redirected to the main application

2. **Take a Hemoglobin Test**
   - Click "Take Test" or "Test Now"
   - Upload a fingernail image or use camera
   - Wait for AI analysis
   - View results and health suggestions

3. **Blood Donation Features**
   - **Request Blood**: Fill out the blood request form
   - **Register as Donor**: Complete donor registration
   - **Browse Requests/Donations**: View available matches

4. **Chat with Health Assistant**
   - Click the chat icon
   - Ask health-related questions
   - Get personalized advice and information

### API Endpoints

#### Authentication
- `POST /api/register` - User registration
- `POST /api/login` - User login
- `GET /api/logout` - User logout

#### User Management
- `GET /api/profile` - Get user profile
- `PUT /api/profile` - Update user profile

#### Hemoglobin Testing
- `POST /api/test` - Analyze fingernail image
- `GET /api/test-history` - Get test history
- `GET /api/stats` - Get user statistics

#### Blood Management
- `GET /api/blood-requests` - Get blood requests
- `POST /api/blood-requests` - Create blood request
- `GET /api/blood-donations` - Get blood donations
- `POST /api/blood-donations` - Register as donor

#### Chatbot
- `POST /api/chat` - Send message to chatbot

## AI Model Details

### Hemoglobin Prediction
The system uses a color-based analysis algorithm that:
- Analyzes fingernail color variations
- Considers RGB values and their relationships
- Applies machine learning heuristics
- Provides confidence scores with results

### Chatbot Intelligence
The chatbot provides:
- Health education about hemoglobin
- Dietary recommendations
- Symptom guidance
- Blood donation information
- General health advice

## Database Schema

### Users
- Basic user information
- Authentication details
- Profile preferences

### Test Results
- Hemoglobin levels
- Test timestamps
- Health suggestions
- Image references

### Blood Requests
- Patient information
- Blood type requirements
- Urgency levels
- Contact details

### Blood Donations
- Donor information
- Availability preferences
- Health restrictions
- Contact details

### Chat Messages
- User queries
- Bot responses
- Conversation history

## Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: Bcrypt password encryption
- **Input Validation**: Server-side validation
- **CORS Protection**: Cross-origin request handling
- **File Upload Security**: Secure image upload handling

## Development

### Adding New Features
1. Update the Flask backend (`app.py`)
2. Add new database models if needed
3. Update the frontend HTML/JavaScript
4. Test thoroughly

### Database Migrations
```bash
# The database is automatically created when running app.py
# For production, consider using Flask-Migrate for database migrations
```

### Environment Variables
- `SECRET_KEY`: Flask secret key for sessions
- `FLASK_ENV`: Development/production environment
- `DATABASE_URL`: Database connection string (for production)

## Production Deployment

### Backend Deployment
1. Use a production WSGI server (Gunicorn)
2. Set up environment variables
3. Use a production database (PostgreSQL/MySQL)
4. Configure HTTPS
5. Set up monitoring and logging

### Frontend Deployment
1. Host static files on a CDN
2. Configure CORS for production domain
3. Update API endpoints
4. Enable compression and caching

## Troubleshooting

### Common Issues

1. **Backend not starting**
   - Check Python version (3.8+)
   - Verify all dependencies are installed
   - Check port 5000 is available

2. **Database errors**
   - Ensure write permissions in project directory
   - Delete `hemoqueen.db` to reset database

3. **Image upload issues**
   - Check file size (max 16MB)
   - Verify image format (JPEG, PNG)
   - Ensure upload directory exists

4. **Authentication problems**
   - Clear browser localStorage
   - Check JWT token expiration
   - Verify API endpoint connectivity

### Debug Mode
Enable debug mode by setting `FLASK_ENV=development` in your `.env` file.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## Future Enhancements

- **Mobile App**: Native iOS/Android applications
- **Advanced AI**: More sophisticated hemoglobin prediction models
- **Telemedicine Integration**: Connect with healthcare providers
- **Lab Integration**: Connect with medical laboratories
- **Multi-language Support**: Internationalization
- **Advanced Analytics**: Health trend analysis and predictions
