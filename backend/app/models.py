from django.conf import settings
from django.db import models

class Translation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                             on_delete=models.CASCADE, related_name="translations")
    source_text = models.TextField()
    translated_text = models.TextField()
    target_lang = models.CharField(max_length=10)
    text_hash = models.CharField(max_length=64, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
