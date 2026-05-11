from django.db import models


# Create your models here.

class Problem(models.Model):
    DIFFICULTY_LEVELS = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    input_format = models.TextField(help_text="Describe how the input will be formatted.")
    output_format = models.TextField(help_text="Describe how the output should be formatted.")

    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_LEVELS)
    input_testcase = models.TextField()
    output_testcase = models.TextField()
    tags = models.CharField(
        max_length=255,
        help_text="Comma-separated list of topics or tags (e.g., DP, Greedy, Graphs).",
        blank=True
    )

    def __str__(self):
        return f"{self.title}"

    def get_tags_list(self):
        return [tag.strip() for tag in self.tags.split(',') if tag.strip()]

class HiddenTestCase(models.Model):
    problem = models.ForeignKey("home.Problem", on_delete=models.CASCADE, related_name="hidden_testcases")
    input_data = models.TextField()
    expected_output = models.TextField()

    def __str__(self):
        return f"Hidden TestCase for Problem {self.problem.title}"
    
class StarterCode(models.Model):
    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('cpp', 'C++'),
        ('c', 'C'),
    ]
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES)
    code = models.TextField()