from .models import ArchivedOutgoing
"""
def archive_letter(letter_obj, action_type):
    ArchivedOutgoing.objects.create(
        original_id=letter_obj.pk,
        dateO=letter_obj.dateO,
        particularO=letter_obj.particularO,
        sender=letter_obj.sender,
        location=letter_obj.location,
        remarkO=letter_obj.remarkO,
        action_type=action_type,
    )"""

def archive_letter(letter_obj, action_type, request):
    username = request.session.get('username', 'Unknown')  # fallback if not logged in

    ArchivedOutgoing.objects.create(
        original_id=letter_obj.pk,
        dateO=letter_obj.dateO,
        particularO=letter_obj.particularO,
        sender=letter_obj.sender,
        location=letter_obj.location,
        remarkO=letter_obj.remarkO,
        action_type=action_type,
        performed_by=username  # ✅ Store username
    )
