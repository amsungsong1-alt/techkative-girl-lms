from celery import shared_task


@shared_task
def ping() -> str:
    """Smoke-test task proving the worker and broker are wired up."""
    return "pong"
