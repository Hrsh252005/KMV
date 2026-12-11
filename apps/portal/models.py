import os
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

def validate_document_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
    if ext not in allowed_extensions:
        raise ValidationError('Only PDF, JPG, and PNG files are accepted.')
    if value.size > 10 * 1024 * 1024:  # 10 MB limit
        raise ValidationError('File size must be under 10 MB.')


def client_vault_upload_path(instance, filename):
    return f"vault/user_{instance.client.id}/{instance.category}/{filename}"


class VaultDocument(models.Model):
    class Category(models.TextChoices):
        PHOTO_ID = 'photo_id', '1. Photo ID (Passport / Driving Licence)'
        PROOF_OF_ADDRESS = 'proof_of_address', '2. Proof of Address'
        PAYSLIPS = 'payslips', "3. Last 3 Months' Payslips"
        P60_ACCOUNTS = 'p60_accounts', '4. P60 / Year-End Accounts'

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending Broker Review'
        APPROVED = 'approved', 'Verified & Approved'
        REJECTED = 'rejected', 'Action Required'

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='vault_documents',
    )
    category = models.CharField(max_length=32, choices=Category.choices)
    file = models.FileField(
        upload_to=client_vault_upload_path,
        validators=[validate_document_file],
    )
    original_filename = models.CharField(max_length=255)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    reviewer_note = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.client.email} — {self.get_category_display()} ({self.original_filename})"
