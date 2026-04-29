from django.db import models
from django.utils import timezone

class Member(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    
    MEMBERSHIP_TYPE_CHOICES = [
        ('Regular', 'Regular'),
        ('Associate', 'Associate'),
    ]

    account_number = models.CharField(max_length=50, unique=True)
    tin = models.CharField(max_length=50, blank=True, null=True, verbose_name="TIN")
    name = models.CharField(max_length=255)
    membership_type = models.CharField(max_length=20, choices=MEMBERSHIP_TYPE_CHOICES, default='Regular')
    date_of_birth = models.DateField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    occupation = models.CharField(max_length=100)
    subscription = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    cbu = models.DecimalField(max_digits=12, decimal_places=2, default=0.00, verbose_name="CBU")
    initial_paid_up = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    savings = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Logic: initial paid up amount is directly added to CBU
        if not self.pk:
            self.cbu += self.initial_paid_up
        super(Member, self).save(*args, **kwargs)

    def __str__(self):
        return self.name
