from django.db import models

class GuideLead(models.Model):
    GUIDE_CHOICES = [
        ('first-time-buyer', 'The Ultimate First-Time Buyer Roadmap'),
        ('smart-remortgager', "The Smart Remortgager's Guide"),
    ]

    first_name = models.CharField(max_length=100)
    email = models.EmailField()
    guide_slug = models.CharField(max_length=50, choices=GUIDE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.first_name} ({self.email}) - {self.get_guide_slug_display()}"
