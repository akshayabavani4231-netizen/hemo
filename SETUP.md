# HemoQueen Quick Setup Guide

## 🚀 Quick Start

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Environment File
Create a `.env` file in the root directory with:
```
SECRET_KEY=hemoqueen-secret-key-2024
FLASK_ENV=development
```

### 3. Start the Backend
```bash
python app.py
```

### 4. Open the Application
- Open `login.html` in your browser
- Register a new account or login
- Start using HemoQueen!

## 🔧 Features Implemented

✅ **Complete Backend with Database**
- User authentication (login/register)
- Hemoglobin testing with AI analysis
- Blood donation management
- User profiles and test history
- Intelligent chatbot

✅ **AI-Powered Hemoglobin Testing**
- Image upload and camera capture
- Color-based analysis algorithm
- Real-time results with confidence scores
- Health suggestions based on results

✅ **Blood Donation System**
- Request blood donations
- Register as a donor
- Browse available donors/requests
- Contact management

✅ **User Management**
- Secure authentication with JWT
- User profiles with health information
- Test history tracking
- Personal statistics

✅ **Intelligent Chatbot**
- Health education about hemoglobin
- Dietary recommendations
- Symptom guidance
- Blood donation information

✅ **Modern UI/UX**
- Responsive design
- Smooth animations
- Interactive elements
- Professional styling

## 🎯 How to Use

1. **Take a Test**: Upload a fingernail image for hemoglobin analysis
2. **Blood Donation**: Request blood or register as a donor
3. **Health Assistant**: Chat with the AI for health advice
4. **Profile Management**: Update your personal information
5. **View History**: Track your test results over time

## 🔍 Troubleshooting

- **Backend not starting**: Check Python version (3.8+) and dependencies
- **Database errors**: Delete `hemoqueen.db` to reset
- **Image upload issues**: Check file size (max 16MB) and format
- **Authentication problems**: Clear browser localStorage

## 📱 API Endpoints

- `POST /api/register` - User registration
- `POST /api/login` - User login
- `POST /api/test` - Analyze fingernail image
- `GET /api/blood-requests` - Get blood requests
- `POST /api/blood-requests` - Create blood request
- `GET /api/blood-donations` - Get blood donations
- `POST /api/blood-donations` - Register as donor
- `POST /api/chat` - Chat with health assistant

## 🎉 Ready to Use!

The application is now fully functional with:
- Working AI analysis
- Database storage
- User authentication
- Blood donation system
- Intelligent chatbot
- Modern responsive UI

Start exploring HemoQueen today! 🏥
