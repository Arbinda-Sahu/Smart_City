from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from complaints.models import Category
from accounts.models import User

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate initial data for the Smart City platform'

    def handle(self, *args, **options):
        # Create categories
        categories = [
            {'name': 'Road Issues', 'description': 'Potholes, road damage, traffic signs, street lights', 'icon': 'fas fa-road'},
            {'name': 'Sanitation', 'description': 'Garbage collection, waste management, cleanliness', 'icon': 'fas fa-trash'},
            {'name': 'Water Issues', 'description': 'Water supply, leaks, drainage, flooding', 'icon': 'fas fa-tint'},
            {'name': 'Electricity', 'description': 'Power outages, electrical issues, street lighting', 'icon': 'fas fa-bolt'},
            {'name': 'Public Safety', 'description': 'Security concerns, emergency situations, safety hazards', 'icon': 'fas fa-shield-alt'},
            {'name': 'Environment', 'description': 'Pollution, air quality, noise, green spaces', 'icon': 'fas fa-leaf'},
            {'name': 'Infrastructure', 'description': 'Buildings, bridges, construction, maintenance', 'icon': 'fas fa-building'},
            {'name': 'Health', 'description': 'Healthcare facilities, medical emergencies, public health', 'icon': 'fas fa-heartbeat'},
        ]
        
        for cat_data in categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'icon': cat_data['icon']
                }
            )
            if created:
                self.stdout.write(f'Created category: {category.name}')
            else:
                self.stdout.write(f'Category already exists: {category.name}')
        
        # Create sample users
        # Citizen user
        citizen, created = User.objects.get_or_create(
            username='citizen1',
            defaults={
                'email': 'citizen1@example.com',
                'first_name': 'John',
                'last_name': 'Doe',
                'role': 'citizen',
                'phone_number': '+1234567890',
                'address': '123 Main St, City, State',
                'is_verified': True
            }
        )
        if created:
            citizen.set_password('password123')
            citizen.save()
            self.stdout.write('Created citizen user: citizen1')
        else:
            self.stdout.write('Citizen user already exists: citizen1')
        
        # Official user
        official, created = User.objects.get_or_create(
            username='official1',
            defaults={
                'email': 'official1@smartcity.gov',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'role': 'official',
                'phone_number': '+1234567891',
                'address': '456 Government Ave, City, State',
                'is_verified': True
            }
        )
        if created:
            official.set_password('password123')
            official.save()
            self.stdout.write('Created official user: official1')
        else:
            self.stdout.write('Official user already exists: official1')
        
        # Set admin password
        try:
            admin = User.objects.get(username='admin')
            admin.set_password('admin123')
            admin.role = 'official'
            admin.is_verified = True
            admin.save()
            self.stdout.write('Updated admin user password and role')
        except User.DoesNotExist:
            self.stdout.write('Admin user not found')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully populated initial data!')
        )
        self.stdout.write('\nSample users created:')
        self.stdout.write('Citizen: citizen1 / password123')
        self.stdout.write('Official: official1 / password123')
        self.stdout.write('Admin: admin / admin123')
