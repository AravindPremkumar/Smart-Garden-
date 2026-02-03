from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, GardenImage, FlowerRecommendation, LeafAnalysis, PlantHealthMonitor

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'phone_number', 'garden_size', 'location', 'preferences')

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Email or Username", widget=forms.TextInput(attrs={'autofocus': True}))

class GardenImageForm(forms.ModelForm):
    class Meta:
        model = GardenImage
        fields = ['image']

class LeafAnalysisForm(forms.ModelForm):
    class Meta:
        model = LeafAnalysis
        fields = ['image']

class FlowerRecommendationForm(forms.ModelForm):
    SUNLIGHT_CHOICES = [
        ('Full Sun', 'Full Sun (6+ hours)'),
        ('Partial Shade', 'Partial Shade (3-6 hours)'),
        ('Full Shade', 'Full Shade (< 3 hours)'),
    ]
    AREA_CHOICES = [
        ('Small', 'Small (Balcony/Patio)'),
        ('Medium', 'Medium (Backyard)'),
        ('Large', 'Large (Estate/Farm)'),
    ]
    STYLE_CHOICES = [
        ('Budget', 'Budget Friendly'),
        ('Minimal', 'Minimalist'),
        ('Colorful', 'Vibrant & Colorful'),
        ('Luxury', 'Premium & Exotic'),
    ]
    SOIL_CHOICES = [
        ('Not Sure', 'Not Sure / Generic'),
        ('Loamy', 'Loamy (Balanced)'),
        ('Sandy', 'Sandy (Well Draining)'),
        ('Clay', 'Clay (Heavy/Moisture)'),
    ]
    
    sunlight = forms.ChoiceField(choices=SUNLIGHT_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    area_size = forms.ChoiceField(choices=AREA_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    soil_type = forms.ChoiceField(choices=SOIL_CHOICES, required=False, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    style_preference = forms.ChoiceField(choices=STYLE_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    house_color = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'e.g. White, Beige, Dark Gray', 'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))

    class Meta:
        model = FlowerRecommendation
        fields = ['sunlight', 'area_size', 'soil_type', 'house_color', 'style_preference']

class PlantHealthMonitorForm(forms.ModelForm):
    LEAF_CHOICES = [
        ('Healthy', 'Healthy / Green'),
        ('Wilting', 'Wilting / Drooping'),
        ('Spotted', 'Spotted / Discolored'),
        ('Dry', 'Crispy / Dry Edges'),
    ]
    COLOR_CHOICES = [
        ('Dark Green', 'Lush Dark Green'),
        ('Light Green', 'Pale / Light Green'),
        ('Yellow', 'Yellowish'),
        ('Brown', 'Brown / Burnt'),
    ]
    DRYNESS_CHOICES = [
        ('Moist', 'Moist (Balanced)'),
        ('Dry', 'Dry (Needs Water)'),
        ('Very Dry', 'Very Dry (Urgent)'),
    ]

    leaf_condition = forms.ChoiceField(choices=LEAF_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    plant_color = forms.ChoiceField(choices=COLOR_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))
    soil_dryness = forms.ChoiceField(choices=DRYNESS_CHOICES, widget=forms.Select(attrs={'class': 'w-full bg-slate-50 border border-slate-200 rounded-2xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-green-400'}))

    class Meta:
        model = PlantHealthMonitor
        fields = ['leaf_condition', 'plant_color', 'soil_dryness']
