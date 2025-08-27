from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from .models import Question

class QuestionModelTests(TestCase):
    def test_was_published_recently_with_old_question(self):
        q = Question(pub_date=timezone.now() - timedelta(days=30))
        self.assertIs(q.was_published_recently(), False)

    def test_was_published_recently_with_recent_question(self):
        q = Question(pub_date=timezone.now() - timedelta(hours=1))
        self.assertIs(q.was_published_recently(), True)

    def test_was_published_recently_with_future_question(self):
        q = Question(pub_date=timezone.now() + timedelta(days=1))
        self.assertIs(q.was_published_recently(), False)
