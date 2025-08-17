import asyncio
from src.core import AdaptiveLearningWorkflow, ContentManager, AssessmentSystem

async def demo_adaptive_learning():
    """Demo the adaptive learning system"""
    
    print("🚀 Starting Adaptive Learning System Demo")
    print("=" * 50)
    
    # Initialize the system
    workflow = AdaptiveLearningWorkflow()
    content_manager = ContentManager()
    assessment_system = AssessmentSystem()
    
    # Show system info
    print("\n📚 System Information:")
    workflow_info = workflow.get_workflow_info()
    print(f"Workflow Type: {workflow_info['workflow_type']}")
    print(f"Available Subjects: {', '.join(workflow_info['subjects_available'])}")
    print(f"Adaptive Features: {', '.join(workflow_info['adaptive_features'])}")
    
    # Show learning path
    print("\n📖 Learning Path Available:")
    learning_path = content_manager.get_learning_path()
    print(f"Subject: {learning_path.subject}")
    print(f"Total Lessons: {len(learning_path.lessons)}")
    
    for i, lesson in enumerate(learning_path.lessons, 1):
        print(f"  {i}. {lesson.title} ({lesson.difficulty}, {lesson.duration} min)")
    
    # Start learning session
    print("\n🎯 Starting Learning Session...")
    user_id = "demo_user_123"
    
    try:
        result = await workflow.start_learning(user_id, "Python")
        
        if result["success"]:
            print("\n✅ Learning Session Completed Successfully!")
            print(f"User ID: {result['user_id']}")
            print(f"Subject: {result['subject']}")
            print(f"Current Lesson: {result['current_lesson']}")
            
            if result['test_result']:
                print(f"\n📊 Test Results:")
                print(f"  Score: {result['test_result']['score']}%")
                print(f"  Passed: {'Yes' if result['test_result']['passed'] else 'No'}")
            
            if result['difficulty_adjustment']:
                print(f"\n🔄 Difficulty Adjustment:")
                print(f"  Action: {result['difficulty_adjustment']['action']}")
                print(f"  Message: {result['difficulty_adjustment']['message']}")
            
            if result['next_lesson']:
                print(f"\n➡️  Next Lesson: {result['next_lesson']}")
            
            # Show conversation messages
            print(f"\n💬 Conversation Summary:")
            print(f"  Total Messages: {len(result['messages'])}")
            
            for i, msg in enumerate(result['messages'], 1):
                role = msg['role'].title()
                content_preview = msg['content'][:100] + "..." if len(msg['content']) > 100 else msg['content']
                print(f"  {i}. {role}: {content_preview}")
            
        else:
            print(f"\n❌ Error: {result.get('error', 'Unknown error')}")
    
    except Exception as e:
        print(f"\n❌ Demo failed with error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed!")

def demo_content_manager():
    """Demo the content manager separately"""
    print("\n📚 Content Manager Demo:")
    print("-" * 30)
    
    content_manager = ContentManager()
    
    # Get first lesson
    first_lesson = content_manager.get_learning_path().lessons[0]
    print(f"First Lesson: {first_lesson.title}")
    print(f"Difficulty: {first_lesson.difficulty}")
    print(f"Duration: {first_lesson.duration} minutes")
    
    # Get assessment
    assessment = content_manager.get_assessment(first_lesson.id)
    if assessment:
        print(f"\nAssessment Questions: {len(assessment.questions)}")
        print(f"Passing Score: {assessment.passing_score}%")
        
        print("\nSample Questions:")
        for i, question in enumerate(assessment.questions[:2], 1):
            print(f"  {i}. {question}")

def demo_assessment_system():
    """Demo the assessment system separately"""
    print("\n📝 Assessment System Demo:")
    print("-" * 30)
    
    assessment_system = AssessmentSystem()
    
    # Test different scores
    test_scores = [95, 75, 45]
    current_difficulty = "medium"
    
    for score in test_scores:
        recommendation = assessment_system.get_adaptive_recommendation(score, current_difficulty)
        print(f"Score {score}%: {recommendation['action']} - {recommendation['message']}")

def main():
    """Main demo function"""
    print("🎓 Adaptive Learning System - Demo Mode")
    print("This demo shows how the system works with simulated user interactions.")
    
    # Run individual component demos
    demo_content_manager()
    demo_assessment_system()
    
    # Run full workflow demo
    asyncio.run(demo_adaptive_learning())

if __name__ == "__main__":
    main()
