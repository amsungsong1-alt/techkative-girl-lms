from django.conf import settings
from django.db import models


class DisplayPreferences(models.Model):
    """Per-learner display modes. Stored as preferences only, never as a reason or diagnosis (rule 5)."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="display_preferences"
    )
    large_text = models.BooleanField(default=False)
    high_contrast = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "display preferences"

    def __str__(self):
        return f"Display preferences for user {self.user_id}"
