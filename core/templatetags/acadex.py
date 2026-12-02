from django import template

from core.models import PasswordResetRequest

register = template.Library()


@register.simple_tag
def pending_resets():
    """Number of unresolved password reset requests (shown as the admin badge)."""
    return PasswordResetRequest.objects.filter(resolved=False, user__deleted_at__isnull=True).count()
