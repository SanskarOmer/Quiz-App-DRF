from django.db import models

# Create your models here.

class Quiz(models.Model):
    title = models.CharField(max_length=200)
    

    def __str__(self):
        return self.title
    
class Questions(models.Model):
    quiz = models.ForeignKey(Quiz, related_name='questions', on_delete=models.CASCADE)
    question_text = models.CharField(max_length=500)
    

    def __str__(self):
        return self.question_text
    
class Answer(models.Model):
    question = models.ForeignKey(Questions, related_name='answers', on_delete=models.CASCADE)
    answer_text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)
    

    def __str__(self):
        return self.answer_text