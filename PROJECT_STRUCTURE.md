# 📁 Project Structure Overview

```
🎓 adaptive_learning_system/
├── 📁 src/                           # 🗂️ Source code directory
│   ├── 📁 core/                      # ⚙️ Core system components
│   │   ├── __init__.py              # 📦 Package exports
│   │   ├── models.py                # 🏗️ Data models
│   │   ├── content_manager.py       # 📚 Lesson content
│   │   ├── assessment_system.py     # 📝 Test grading
│   │   ├── adaptive_learning_workflow.py # 🔄 LangGraph workflow
│   │   ├── llm_service.py           # 🤖 AI service
│   │   └── config.py                # ⚙️ Configuration
│   ├── 📁 api/                       # 🌐 API endpoints
│   │   ├── __init__.py              # 📦 API package
│   │   └── api_adaptive_learning.py # 🚀 FastAPI server
│   └── 📁 demo/                      # 🎮 Demo & testing
│       ├── __init__.py              # 📦 Demo package
│       └── demo_adaptive_learning.py # 🎯 System demo
├── 🚀 main.py                        # 🎯 Main entry point
├── 📋 requirements.txt                # 📦 Python dependencies
├── 🔐 .env                           # 🔑 Environment variables
├── 📖 README.md                      # 📚 Documentation
└── 📁 PROJECT_STRUCTURE.md           # 📋 This file
```

## 🎯 **What Each Directory Does**

### **`src/core/`** - The Brain 🧠
- **`models.py`** - Defines all data structures (lessons, assessments, users)
- **`content_manager.py`** - Manages Python lesson content and learning paths
- **`assessment_system.py`** - Grades tests and provides adaptive recommendations
- **`adaptive_learning_workflow.py`** - LangGraph workflow that orchestrates everything
- **`llm_service.py`** - Connects to Google's Gemini AI for intelligent responses
- **`config.py`** - System configuration and environment variables

### **`src/api/`** - The Interface 🌐
- **`api_adaptive_learning.py`** - FastAPI server with REST endpoints
- Provides web interface for the learning system
- Handles HTTP requests for lessons, assessments, and progress

### **`src/demo/`** - The Showcase 🎮
- **`demo_adaptive_learning.py`** - Demonstrates the entire system
- Shows how lessons, assessments, and adaptive features work
- Perfect for testing and understanding the system

## 🚀 **How to Use**

### **Quick Start**
```bash
# Install dependencies
pip install -r requirements.txt

# Run the demo
python main.py demo

# Start the API server
python main.py api
```

### **File Organization Benefits**
✅ **Clean separation** - Core logic, API, and demos are separate  
✅ **Easy imports** - Use relative imports within packages  
✅ **Scalable** - Easy to add new features and modules  
✅ **Maintainable** - Clear structure makes code easy to find  
✅ **Professional** - Follows Python packaging best practices  

## 🔄 **Data Flow**

```
User Request → API → Core Workflow → AI Service → Response
     ↓              ↓              ↓           ↓
  Frontend    FastAPI Server   LangGraph    Google Gemini
```

## 📚 **Learning Path Structure**

```
Python Learning Path
├── Lesson 1: Variables & Data Types (Easy)
├── Lesson 2: Loops (Easy)  
├── Lesson 3: Functions (Medium)
├── Lesson 4: Data Structures (Medium)
└── Lesson 5: Error Handling (Hard)
```

Each lesson has:
- 📖 **Content** - Explanations and examples
- 📝 **Assessment** - Test questions
- 🎯 **Practice** - Hands-on exercises
- 🔄 **Adaptive Logic** - Difficulty adjustment based on performance

---

**This structure makes the system easy to understand, modify, and extend! 🎉**
