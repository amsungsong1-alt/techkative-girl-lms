from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Custom user model, created at project start so P2 can add roles and phone/PIN login without a
    disruptive user-model swap. Keep personal data to the minimum (CLAUDE.md rule 5)."""

    class Meta:
        db_table = "accounts_user"
