from django.shortcuts import render
from .models import *
from .serializers import QuizSerializer
from rest_framework import viewsets , status
from rest_framework.response import Response
from rest_framework.decorators import action


# Create your views here.

class QuizViewSet(viewsets.ModelViewSet):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    
    @action(detail=True, methods=['post'])
    def submit_answers(self, request, pk=None):
        question_id = request.data.get("question_id")
        answer_id = request.data.get("answer_id")

        try:
            question = Questions.objects.get(id=question_id, quiz_id=pk)
        except Questions.DoesNotExist:
            return Response({"error": "Question not found"}, status=404)

        try:
            answer = question.answer.get(id=answer_id)
        except Answer.DoesNotExist:
            return Response({"error": "Answer not found"}, status=404)

        if answer.is_correct():
            return Response({"result": "Correct!"}, status=200)
        else:
            return Response({"result": "Incorrect!"}, status=200)
        
    
    @action(detail=True, methods=['post'])
    def add_question(self, request, pk=None):
        quiz = self.get_object()
        question_text = request.data.get("question_text")
        answers_data = request.data.get("answers", [])

        question = Questions.objects.create(quiz=quiz, question_text=question_text)

        for answer_data in answers_data:
            Answer.objects.create(
                question=question,
                answer_text=answer_data['text'],
                is_correct=answer_data['is_correct']
            )

        return Response({"message": "Question added successfully"}, status=status.HTTP_201_CREATED)