# Smart City Feedback & Management System

A comprehensive full-stack web application that bridges the communication gap between citizens and government officials in addressing civic issues such as road damage, sanitation, or waste management.

## 🚀 Features

### User Authentication
- Secure login/signup for citizens and government officials
- Role-based access control (Citizens vs Officials)
- Token-based authentication for API access

### Citizen Dashboard
- Complaint submission form with fields: title, description, category, urgency level
- Image upload with GPS location capture
- Real-time complaint status tracking (submitted, under review, resolved)
- Push notifications for updates
- AI-powered complaint categorization

### Government Official Dashboard
- List of complaints with AI-powered categorization
- Priority levels (high/medium/low) assigned by AI
- AI-powered image verification with confidence scores
- Options to accept, reject, or update complaints
- Analytics dashboard with filters (category, urgency, location)

### AI/ML Integration
- Complaint categorization and prioritization using NLP
- Image verification using computer vision
- AI chatbot for user assistance and language translation
- Smart priority scoring system

### Real-Time Notifications
- Django Channels (WebSockets) for instant status updates
- Email notifications for important updates
- Push notifications for mobile users

## 🛠️ Technology Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API development
- **Django Channels** - WebSocket support for real-time features
- **PostgreSQL/SQLite** - Database (SQLite for development)
- **Celery** - Background task processing
- **Redis** - Caching and message broker

### Frontend
- **HTML5** - Structure
- **Tailwind CSS** - Styling and responsive design
- **JavaScript (ES6+)** - Interactive functionality
- **WebSocket** - Real-time communication

### AI/ML Services
- **OpenAI API** - Natural language processing
- **Google Vision API** - Image analysis
- **Custom AI Services** - Categorization and prioritization

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js (for frontend assets)
- Redis (for real-time features)
- PostgreSQL (for production)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Smart_City
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment variables**
   Create a `.env` file in the project root:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=smart_city
   DB_USER=postgres
   DB_PASSWORD=your-password
   DB_HOST=localhost
   DB_PORT=5432
   REDIS_URL=redis://localhost:6379
   OPENAI_API_KEY=your-openai-key
   GOOGLE_VISION_API_KEY=your-vision-key
   ```

5. **Database setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py populate_data
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the server**
   ```bash
   python manage.py runserver
   ```

## 🎯 Usage

### Sample Users
The system comes with pre-configured sample users:
- **Citizen**: `citizen1` / `password123`
- **Official**: `official1` / `password123`
- **Admin**: `admin` / `admin123`

### API Endpoints

#### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - User profile

#### Complaints
- `GET /api/complaints/` - List complaints
- `POST /api/complaints/create/` - Create complaint
- `GET /api/complaints/{id}/` - Get complaint details
- `PUT /api/complaints/{id}/` - Update complaint
- `POST /api/complaints/{id}/updates/` - Add complaint update
- `POST /api/complaints/{id}/rate/` - Rate complaint

#### AI Services
- `POST /api/ai/categorize/` - Categorize complaint
- `POST /api/ai/verify-image/` - Verify image
- `POST /api/ai/chatbot/` - Chatbot interaction
- `POST /api/ai/translate/` - Translate text

#### Notifications
- `GET /api/notifications/` - List notifications
- `POST /api/notifications/{id}/mark-read/` - Mark notification as read
- `GET /api/notifications/unread-count/` - Get unread count

## 🏗️ Project Structure

```
Smart_City/
├── smart_city/           # Django project settings
├── accounts/             # User management app
├── complaints/           # Complaint management app
├── notifications/        # Real-time notifications app
├── ai_services/          # AI/ML integration app
├── templates/            # HTML templates
├── static/              # Static files (CSS, JS, images)
├── media/               # User uploaded files
├── requirements.txt     # Python dependencies
└── manage.py           # Django management script
```

## 🔧 Configuration

### Database
The application uses SQLite by default for development. For production, configure PostgreSQL in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'smart_city',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Redis Configuration
For real-time features, ensure Redis is running:

```bash
# Windows (using Redis for Windows)
redis-server

# Linux/Mac
sudo systemctl start redis
```

### AI Services
Configure AI service API keys in your `.env` file:
- `OPENAI_API_KEY` - For text processing and chatbot
- `GOOGLE_VISION_API_KEY` - For image analysis

## 🚀 Deployment

### Production Settings
1. Set `DEBUG=False` in production
2. Configure proper database settings
3. Set up static file serving
4. Configure email settings for notifications
5. Set up Redis for production
6. Configure WebSocket support

### Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up -d
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Email: support@smartcity.gov
- Documentation: [Link to docs]
- Issues: [GitHub Issues]

## 🎉 Acknowledgments

- Django community for the excellent framework
- Tailwind CSS for the beautiful UI components
- OpenAI for AI services
- All contributors and testers

---

**Smart City Platform** - Building better communities through technology! 🏙️✨

