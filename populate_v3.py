import os
import django
from decimal import Decimal
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bmakb_core.settings')
django.setup()

from membership.models import Member
from django.contrib.auth.models import User

def populate():
    # Create superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Superuser 'admin' created with password 'admin123'")

    # Sample data matching the UI image
    members_data = [
        {
            'account_number': '123',
            'name': 'Flerie Jill M. Montes',
            'tin': '123-456-789',
            'membership_type': 'Regular',
            'date_of_birth': date(2004, 10, 7),
            'age': 21,
            'gender': 'Female',
            'occupation': 'enterprenuer',
            'subscription': Decimal('1000.00'),
            'cbu': Decimal('0.00'),
            'initial_paid_up': Decimal('0.00'),
            'savings': Decimal('0.00'),
            'address': 'Quezon City'
        },
        {
            'account_number': 'BMAKB-001',
            'name': 'Juan Dela Cruz',
            'tin': '987-654-321',
            'membership_type': 'Regular',
            'date_of_birth': date(1990, 1, 1),
            'age': 36,
            'gender': 'Male',
            'occupation': 'Teacher',
            'subscription': Decimal('2000.00'),
            'cbu': Decimal('5000.00'),
            'initial_paid_up': Decimal('1000.00'),
            'savings': Decimal('2500.00'),
            'address': 'Manila'
        },
        {
            'account_number': 'BMAKB-002',
            'name': 'Maria Clara',
            'tin': '555-666-777',
            'membership_type': 'Associate',
            'date_of_birth': date(1995, 5, 15),
            'age': 31,
            'gender': 'Female',
            'occupation': 'Nurse',
            'subscription': Decimal('1500.00'),
            'cbu': Decimal('7500.00'),
            'initial_paid_up': Decimal('1500.00'),
            'savings': Decimal('4000.00'),
            'address': 'Cebu'
        }
    ]

    for data in members_data:
        Member.objects.get_or_create(account_number=data['account_number'], defaults=data)

    print("BMAKB v3 Database populated successfully!")

if __name__ == '__main__':
    populate()
