from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    garden_size = models.CharField(max_length=100, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    
    preferences = models.TextField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.is_superuser:
            self.role = 'admin'
            self.is_staff = True
        elif self.role == 'admin':
            self.is_staff = True
            self.is_superuser = True
        else:
            self.is_staff = False
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username

class GardenImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='garden_images')
    image = models.ImageField(upload_to='gardens/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_analyzed = models.BooleanField(default=False)
    analysis_data = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Garden {self.id} for {self.user.username}"

class LayoutRecommendation(models.Model):
    garden_image = models.OneToOneField(GardenImage, on_delete=models.CASCADE, related_name='layout_recommendation')
    created_at = models.DateTimeField(auto_now_add=True)
    recommendation_data = models.JSONField()

    def __str__(self):
        return f"Layout Plan for Garden {self.garden_image.id}"

class FlowerRecommendation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='flower_recommendations')
    sunlight = models.CharField(max_length=50)
    area_size = models.CharField(max_length=50)
    soil_type = models.CharField(max_length=50, null=True, blank=True)
    house_color = models.CharField(max_length=50)
    style_preference = models.CharField(max_length=50)
    recommendations = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Flower Rec for {self.user.username}"

class LeafAnalysis(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leaf_analyses')
    image = models.ImageField(upload_to='leaves/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_processed = models.BooleanField(default=False)
    disease_name = models.CharField(max_length=200, null=True, blank=True)
    severity = models.CharField(max_length=50, null=True, blank=True)
    treatment = models.TextField(null=True, blank=True)
    suggestions = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Leaf Analysis {self.id} - {self.disease_name}"

class PlantHealthMonitor(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='health_monitors')
    leaf_condition = models.CharField(max_length=100) # Wilting, Healthy, Spots, etc.
    plant_color = models.CharField(max_length=100) # Bright Green, Yellowish, Brown, etc.
    soil_dryness = models.CharField(max_length=50) # Moist, Dry, Very Dry
    created_at = models.DateTimeField(auto_now_add=True)
    care_recommendations = models.JSONField()

    def __str__(self):
        return f"Health Check {self.id} for {self.user.username}"

class GardenBudget(models.Model):
    garden_image = models.OneToOneField(GardenImage, on_delete=models.CASCADE, related_name='budget')
    total_budget = models.DecimalField(max_digits=10, decimal_places=2)
    items_json = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Budget for Garden {self.garden_image.id}"

class Notification(models.Model):
    TYPE_CHOICES = [
        ('Watering', 'Watering Reminder'),
        ('Fertilizing', 'Fertilizer Schedule'),
        ('Pruning', 'Pruning Tip'),
        ('Seasonal', 'Seasonal Alert'),
        ('General', 'General'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='General')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.notification_type}: {self.title}"
