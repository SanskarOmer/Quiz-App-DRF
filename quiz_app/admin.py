from django.contrib import admin
from .models import *

# Register your models here.

class AnswerInline(admin.TabularInline):
    
    model = Answer
    extra = 4
    
class QuestionsAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]    

admin.site.register(Quiz)
admin.site.register(Questions, QuestionsAdmin)

