"""from django.db.models.signals import pre_delete
from django.dispatch import receiver
from .models import incoming, DeletedIncoming

@receiver(pre_delete, sender=incoming)
def backup_deleted_letter(sender, instance, **kwargs):
    DeletedIncoming.objects.create(
        original_id=instance.id,
        dateL=instance.dateL,
        particular=instance.particular,
        address=instance.address,
        action=instance.action,
        remark=instance.remark
    )"""



