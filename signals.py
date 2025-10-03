from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Lead, Feedback
def _notify(subject, message):
    admin_email=getattr(settings,'ADMIN_NOTIFY_EMAIL',None)
    if not admin_email: return
    try:
        send_mail(subject,message,getattr(settings,'DEFAULT_FROM_EMAIL','no-reply@localhost'),[admin_email],fail_silently=True)
    except Exception: pass
@receiver(post_save, sender=Lead)
def notify_lead(sender, instance, created, **kwargs):
    if created and not instance.honeypot:
        _notify(f"Nuovo lead: {instance.name} ({instance.email})", f"Servizio: {instance.service_interest}\nSorgente: {instance.source}\nTelefono: {instance.phone}\nMessaggio:\n{instance.message}")
@receiver(post_save, sender=Feedback)
def notify_feedback(sender, instance, created, **kwargs):
    if created and not instance.honeypot:
        _notify(f"Nuovo feedback: {instance.name} ({instance.rating}/5)", f"Messaggio:\n{instance.message}")
