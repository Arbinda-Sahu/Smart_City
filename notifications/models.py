from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('complaint_submitted', 'Complaint Submitted'),
        ('complaint_updated', 'Complaint Updated'),
        ('complaint_assigned', 'Complaint Assigned'),
        ('complaint_resolved', 'Complaint Resolved'),
        ('complaint_rejected', 'Complaint Rejected'),
        ('system', 'System Notification'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Optional related objects
    complaint_id = models.IntegerField(null=True, blank=True)
    related_url = models.URLField(blank=True)
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"
    
    class Meta:
        ordering = ['-created_at']


class NotificationPreference(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_preferences')
    
    # Email preferences
    email_complaint_updates = models.BooleanField(default=True)
    email_assignments = models.BooleanField(default=True)
    email_resolutions = models.BooleanField(default=True)
    email_system = models.BooleanField(default=True)
    
    # Push notification preferences
    push_complaint_updates = models.BooleanField(default=True)
    push_assignments = models.BooleanField(default=True)
    push_resolutions = models.BooleanField(default=True)
    push_system = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Notification preferences for {self.user.username}"

