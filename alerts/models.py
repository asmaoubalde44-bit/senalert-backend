from django.db import models
from users.models import User
from incidents.models import Incident

class Alert(models.Model):
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE)
    message = models.TextField()
    sent_to = models.ManyToManyField(User, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Alerte - {self.incident.title}"