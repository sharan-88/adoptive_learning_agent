# dynamic_content_manager.py

from .models import Lesson, Assessment, LearningPath
from typing import List, Dict
import uuid

class DynamicContentManager:
    def __init__(self, llm_service):
        self.llm = llm_service
        self.cache_paths: Dict[str, LearningPath] = {}

    async def get_learning_path(self, subject: str, num_lessons: int = 5) -> LearningPath:
        if subject in self.cache_paths:
            return self.cache_paths[subject]

        prompt = (
            f"Generate a course outline for '{subject}'. "
            f"List {num_lessons} lesson titles from easy to hard as a numbered list."
        )
        outline_text = await self.llm.generate_response(prompt)
        titles = [line.split('. ', 1)[1].strip() for line in outline_text.splitlines() if '. ' in line]

        lessons: List[Lesson] = []
        assessments: List[Assessment] = []

        for index, title in enumerate(titles, start=1):
            lesson_content = await self.llm.generate_response(
                f"Create a lesson titled '{title}' for the subject {subject}. "
                "Include explanation and a short example."
            )
            lesson_id = str(uuid.uuid4())
            lesson = Lesson(
                title=title,
                content=lesson_content,
                difficulty="medium",
                duration=20,
                order=index,
                id=lesson_id
            )
            lessons.append(lesson)

            assessment_questions = await self.llm.generate_response(
                f"Generate 5 quiz questions for a lesson titled '{title}' on {subject}. "
                "Return only the questions as a numbered list."
            )
            questions = [q.split('. ', 1)[1] for q in assessment_questions.splitlines() if '. ' in q]

            assessment = Assessment(
                lesson_id=lesson_id,
                questions=questions,
                answers=["" for _ in questions],  # placeholders
                passing_score=80
            )
            assessments.append(assessment)

        path = LearningPath(subject=subject, lessons=lessons, assessments=assessments)
        self.cache_paths[subject] = path
        return path

    async def get_lesson(self, lesson_id: str) -> Lesson:
        for path in self.cache_paths.values():
            for lesson in path.lessons:
                if lesson.id == lesson_id:
                    return lesson
        return None

    async def get_assessment(self, lesson_id: str) -> Assessment:
        for path in self.cache_paths.values():
            for assessment in path.assessments:
                if assessment.lesson_id == lesson_id:
                    return assessment
        return None
