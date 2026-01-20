from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta

class Product(models.Model):
    FREQUENCY_CHOICES = [
        (7, 'Weekly'),
        (30, 'Monthly'),
        (90, 'Quarterly (3 Months)'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    link = models.URLField(help_text="Paste Amazon, Flipkart, or Meesho product link here")
    frequency_days = models.IntegerField(choices=FREQUENCY_CHOICES, default=30)
    last_ordered_date = models.DateField()
    next_reorder_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # AI/Predictive Logic: 
        # Calculate next reorder date automatically based on the last ordered date and usage frequency
        if self.last_ordered_date:
            self.next_reorder_date = self.last_ordered_date + timedelta(days=self.frequency_days)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.user.username})"
