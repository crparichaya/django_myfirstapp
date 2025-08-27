# polls/admin.py
from django.contrib import admin
from .models import Question, Choice

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3 
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]


    list_display = ("question_text", "pub_date", "was_published_recently_admin")


    list_filter = ["pub_date"]                  
    search_fields = ["question_text"]         
    date_hierarchy = "pub_date"                 
    ordering = ("-pub_date",)                  

    # inline choices 
    inlines = [ChoiceInline]

    @admin.display(boolean=True, ordering="pub_date", description="Published recently?")
    def was_published_recently_admin(self, obj):
        return obj.was_published_recently()

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ("choice_text", "question", "votes")
