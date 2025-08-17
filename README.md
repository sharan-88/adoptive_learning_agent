# 🎓 Adaptive Learning System

An AI-powered adaptive learning system that personalizes Python programming lessons based on user performance and test scores.

## ✨ Features

- **Adaptive Learning Paths**: Lessons automatically adjust difficulty based on test performance
- **Smart Assessment System**: AI-powered test grading with personalized feedback
- **Progress Tracking**: Monitor learning progress and completion rates
- **Dynamic Difficulty**: Automatically increase/decrease lesson complexity
- **Practice Questions**: Generate targeted practice based on lesson content

## 🏗️ Project Structure

```
adaptive_learning_system/
├── src/                           # Source code
│   ├── core/                      # Core system components
│   │   ├── __init__.py           # Core package exports
│   │   ├── models.py             # Data models (Lesson, Assessment, etc.)
│   │   ├── content_manager.py    # Lesson content management
│   │   ├── assessment_system.py  # Test grading and adaptive logic
│   │   ├── adaptive_learning_workflow.py # LangGraph workflow
│   │   ├── llm_service.py        # Google Gemini LLM integration
│   │   └── config.py             # Configuration settings
│   ├── api/                       # API endpoints
│   │   ├── __init__.py           # API package
│   │   └── api_adaptive_learning.py # FastAPI server
│   └── demo/                      # Demo and testing
│       ├── __init__.py            # Demo package
│       └── demo_adaptive_learning.py # System demonstration
├── main.py                        # Main entry point
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create this)
└── README.md                      # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_MODEL=gemini-1.5-flash
```

### 3. Run the System

```bash
# Run the demo
python main.py demo

# Start the API server
python main.py api

# Run tests (when implemented)
python main.py test
```

## 📚 How It Works

### Learning Flow

1. **User starts learning Python** → System creates personalized learning path
2. **Lesson presentation** → AI presents content at appropriate difficulty level
3. **Assessment** → User takes test to demonstrate understanding
4. **Performance evaluation** → System grades test and analyzes results
5. **Difficulty adjustment** → AI recommends next steps based on performance
6. **Next lesson** → System presents next lesson at adjusted difficulty

### Adaptive Features

- **Score ≥ 90%**: Increase difficulty, move to next lesson
- **Score 70-89%**: Maintain current difficulty, continue learning
- **Score < 70%**: Decrease difficulty, provide additional practice

## 🔌 API Endpoints

When running the API server (`python main.py api`), the following endpoints are available:

- `GET /` - System status
- `GET /info` - Workflow information
- `GET /subjects` - Available learning subjects
- `GET /learning-path/{subject}` - Get learning path structure
- `GET /lesson/{lesson_id}` - Get specific lesson content
- `GET /assessment/{lesson_id}` - Get lesson assessment
- `POST /start-learning` - Begin learning session
- `POST /submit-assessment` - Submit test answers
- `GET /practice-questions/{lesson_id}` - Get practice questions

## 🎯 Python Learning Path

The system includes 5 progressive Python lessons:

1. **Python Basics** - Variables and Data Types (15 min, Easy)
2. **Loops** - For and While loops (20 min, Easy)
3. **Functions** - Function definition and usage (25 min, Medium)
4. **Data Structures** - Lists and Dictionaries (30 min, Medium)
5. **Error Handling** - Try-except blocks (35 min, Hard)

Each lesson includes:
- Clear explanations with code examples
- Practice exercises
- Assessment questions
- Adaptive difficulty adjustment

## 🔧 Development

### Adding New Subjects

1. Create new lesson content in `src/core/content_manager.py`
2. Define assessments for each lesson
3. Update the workflow to handle new subjects

### Modifying Difficulty Logic

Adjust the adaptive recommendations in `src/core/assessment_system.py`:
- Score thresholds for difficulty changes
- Custom feedback messages
- Practice question generation

### Extending the Workflow

Add new nodes to the LangGraph workflow in `src/core/adaptive_learning_workflow.py`:
- Additional learning activities
- Different assessment types
- Enhanced progress tracking

## 🧪 Testing

```bash
# Run the demo to see the system in action
python main.py demo

# Start the API server for testing endpoints
python main.py api
```

## 🚧 Future Enhancements

- **Multi-subject support** (JavaScript, Java, etc.)
- **Interactive coding exercises**
- **Real-time collaboration**
- **Advanced analytics dashboard**
- **Mobile app integration**
- **Voice-based interactions**

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For questions or issues:
1. Check the demo script for usage examples
2. Review the API documentation at `/docs` when running the server
3. Examine the code comments for implementation details

---

**Happy Learning! 🎉**

This system demonstrates how AI can create personalized, adaptive learning experiences that grow with each user's capabilities.

