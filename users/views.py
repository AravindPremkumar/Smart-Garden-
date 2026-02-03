from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .decorators import admin_required
from .forms import CustomUserCreationForm, CustomAuthenticationForm, GardenImageForm, FlowerRecommendationForm, LeafAnalysisForm, PlantHealthMonitorForm
from .models import User, GardenImage, LayoutRecommendation, FlowerRecommendation, LeafAnalysis, PlantHealthMonitor, GardenBudget, Notification
from django.contrib import messages
import json
from .dummy_utils import (
    get_dummy_garden_analysis, 
    get_dummy_leaf_analysis, 
    get_dummy_layout_recommendation, 
    get_dummy_care_recommendations, 
    get_dummy_budget_calculation,
    get_dummy_notifications
)

@login_required
def notifications_view(request):
    # Ensure dummy notifications exist if none are present
    if not Notification.objects.filter(user=request.user).exists():
        dummies = get_dummy_notifications()
        for note in dummies:
            Notification.objects.create(
                user=request.user,
                title=note['title'],
                message=note['message'],
                notification_type=note['type']
            )
            
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'users/notifications.html', {'notifications': notifications})

@login_required
def mark_notification_read_view(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect('notifications')

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend='users.backends.EmailOrPhoneBackend')
            messages.success(request, "Registration successful.")
            return redirect('dashboard')
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                if user.role == 'admin':
                    return redirect('admin_dashboard')
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = CustomAuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('login')

def home_view(request):
    return render(request, 'index.html')

@login_required
def dashboard_view(request):
    images = request.user.garden_images.all().order_by('-uploaded_at')
    leaf_analyses = request.user.leaf_analyses.all().order_by('-uploaded_at')
    return render(request, 'users/dashboard.html', {
        'images': images,
        'leaf_analyses': leaf_analyses
    })

@login_required
def upload_garden_view(request):
    if request.method == 'POST':
        form = GardenImageForm(request.POST, request.FILES)
        if form.is_valid():
            garden_image = form.save(commit=False)
            garden_image.user = request.user
            garden_image.save()
            messages.success(request, "Garden image uploaded successfully!")
            return redirect('analyze_garden', pk=garden_image.pk)
    else:
        form = GardenImageForm()
    return render(request, 'users/upload_garden.html', {'form': form})

@login_required
def analyze_garden_view(request, pk):
    garden_image = get_object_or_404(GardenImage, pk=pk, user=request.user)
    
    if not garden_image.is_analyzed:
        # Using dummy data instead of API
        ai_data = get_dummy_garden_analysis()
        garden_image.analysis_data = ai_data
        garden_image.is_analyzed = True
        garden_image.save()
    
    return render(request, 'users/analyze_garden.html', {
        'garden_image': garden_image, 
        'analysis_data_json': json.dumps(garden_image.analysis_data)
    })

@login_required
def layout_recommendation_view(request, pk):
    garden_image = get_object_or_404(GardenImage, pk=pk, user=request.user)
    
    # Check if a layout already exists
    layout = LayoutRecommendation.objects.filter(garden_image=garden_image).first()
    
    if not layout:
        # Create it with dummy data immediately to satisfy NOT NULL constraint
        ai_data = get_dummy_layout_recommendation()
        layout = LayoutRecommendation.objects.create(
            garden_image=garden_image,
            recommendation_data=ai_data
        )
    elif not layout.recommendation_data:
        # Fallback if data is somehow empty
        layout.recommendation_data = get_dummy_layout_recommendation()
        layout.save()
    
    return render(request, 'users/layout_recommendation.html', {
        'garden_image': garden_image,
        'layout': layout,
        'layout_data_json': json.dumps(layout.recommendation_data)
    })

@login_required
def flower_recommendation_view(request):
    recommended_flowers = None
    if request.method == 'POST':
        form = FlowerRecommendationForm(request.POST)
        if form.is_valid():
            recommendation = form.save(commit=False)
            recommendation.user = request.user
            
            style = form.cleaned_data['style_preference']
            sun = form.cleaned_data['sunlight']
            soil = form.cleaned_data['soil_type']
            
            flower_library = [
                {'name': 'Golden Marigold', 'style': 'Budget', 'sun': 'Full Sun', 'soil': 'Any', 'desc': 'Bright, hardy, and very affordable. Grows well in almost any soil.', 'color': '#fbbf24'},
                {'name': 'White Orchid', 'style': 'Luxury', 'sun': 'Partial Shade', 'soil': 'Loamy', 'desc': 'Elegant and exotic. Prefers rich, loamy soil and careful moisture.', 'color': '#ffffff'},
                {'name': 'Lavender Mist', 'style': 'Minimal', 'sun': 'Full Sun', 'soil': 'Sandy', 'desc': 'Clean lines, calming scent. Thrives in well-draining sandy soil.', 'color': '#a78bfa'},
                {'name': 'Neon Petunia', 'style': 'Colorful', 'sun': 'Full Sun', 'soil': 'Any', 'desc': 'Explosion of color. Great for all soil types in sunny spots.', 'color': '#ec4899'},
                {'name': 'Peace Lily', 'style': 'Minimal', 'sun': 'Full Shade', 'soil': 'Clay', 'desc': 'Low maintenance beauty. Tolerates heavier clay soils well.', 'color': '#f8fafc'},
                {'name': 'Bird of Paradise', 'style': 'Luxury', 'sun': 'Full Sun', 'soil': 'Loamy', 'desc': 'The crown jewel of tropical luxury. Needs nutrient-rich soil.', 'color': '#ea580c'},
                {'name': 'Zinnia Mix', 'style': 'Budget', 'sun': 'Full Sun', 'soil': 'Any', 'desc': 'Fast growing and colorful. Very forgiving of soil quality.', 'color': '#f43f5e'},
                {'name': 'Midnight Rose', 'style': 'Luxury', 'sun': 'Full Sun', 'soil': 'Clay', 'desc': 'Rare blooms. Prefers fertile clay soil to retain moisture.', 'color': '#4c0519'},
            ]
            
            # Smart filtering based on multi-criteria
            filtered = [f for f in flower_library if f['style'] == style or f['sun'] == sun or f['soil'] == soil or f['soil'] == 'Any']
            # Sort to put best matches (style & sun) first
            filtered.sort(key=lambda x: (x['style'] == style, x['sun'] == sun), reverse=True)
            
            recommendation.recommendations = filtered[:4]
            recommendation.save()
            recommended_flowers = recommendation
    else:
        form = FlowerRecommendationForm()
    
    return render(request, 'users/flower_recommendations.html', {
        'form': form,
        'recommended_flowers': recommended_flowers
    })

@login_required
def upload_leaf_view(request):
    if request.method == 'POST':
        form = LeafAnalysisForm(request.POST, request.FILES)
        if form.is_valid():
            leaf = form.save(commit=False)
            leaf.user = request.user
            leaf.save()
            messages.success(request, "Leaf photo uploaded. Diagnosing...")
            return redirect('leaf_results', pk=leaf.pk)
    else:
        form = LeafAnalysisForm()
    return render(request, 'users/upload_leaf.html', {'form': form})

@login_required
def leaf_analysis_results_view(request, pk):
    leaf = get_object_or_404(LeafAnalysis, pk=pk, user=request.user)
    
    if not leaf.is_processed:
        ai_data = get_dummy_leaf_analysis()
        leaf.disease_name = ai_data.get('disease_name')
        leaf.severity = ai_data.get('severity')
        leaf.treatment = ai_data.get('treatment')
        leaf.suggestions = ai_data.get('suggestions')
        leaf.is_processed = True
        leaf.save()
            
    return render(request, 'users/leaf_analysis_results.html', {'leaf': leaf})

@login_required
def plant_monitor_view(request):
    if request.method == 'POST':
        form = PlantHealthMonitorForm(request.POST)
        if form.is_valid():
            monitor = form.save(commit=False)
            monitor.user = request.user
            # Generate recommendations based on inputs
            ai_data = get_dummy_care_recommendations(
                monitor.leaf_condition, 
                monitor.plant_color, 
                monitor.soil_dryness
            )
            monitor.care_recommendations = ai_data
            monitor.save()
            return redirect('monitor_results', pk=monitor.pk)
    else:
        form = PlantHealthMonitorForm()
    return render(request, 'users/plant_monitor.html', {'form': form})

@login_required
def monitor_results_view(request, pk):
    report = get_object_or_404(PlantHealthMonitor, pk=pk, user=request.user)
    return render(request, 'users/monitor_results.html', {'report': report})

@login_required
def garden_budget_view(request, pk):
    garden_image = get_object_or_404(GardenImage, pk=pk, user=request.user)
    layout = get_object_or_404(LayoutRecommendation, garden_image=garden_image)
    
    budget, created = GardenBudget.objects.get_or_create(garden_image=garden_image, defaults={'total_budget': 0, 'items_json': {}})
    
    # Get style preference from latest recommendation or default to Budget
    recent_rec = FlowerRecommendation.objects.filter(user=request.user).order_by('-created_at').first()
    style = recent_rec.style_preference if recent_rec else 'Budget'
    
    if created or 'shopping_list' not in budget.items_json or budget.items_json.get('style') != style:
        # Calculate based on layout
        flower_count = len(layout.recommendation_data.get('flower_placements', []))
        if flower_count == 0: flower_count = 5 # Default if none detected
        
        budget_data = get_dummy_budget_calculation(flower_count, style=style)
        budget.items_json = budget_data
        budget.total_budget = budget_data['total_budget']
        budget.save()
        
    return render(request, 'users/garden_budget.html', {
        'garden_image': garden_image,
        'budget': budget.items_json,
        'budget_id': budget.pk
    })

@login_required
def place_order_view(request, pk):
    # Dummy order placement
    messages.success(request, "Order placed successfully! local gardeners will contact you soon.")
    return redirect('dashboard')

@admin_required
def admin_dashboard_view(request):
    total_users = User.objects.count()
    total_gardens = GardenImage.objects.count()
    recent_users = User.objects.order_by('-date_joined')[:5]
    
    return render(request, 'users/admin_dashboard.html', {
        'total_users': total_users,
        'total_gardens': total_gardens,
        'recent_users': recent_users
    })

@admin_required
def admin_users_view(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'users/admin_users.html', {'users': users})

@admin_required
def toggle_user_status_view(request, pk):
    user_to_toggle = get_object_or_404(User, pk=pk)
    
    # Safety check: prevent modifying superusers via this view
    if user_to_toggle.is_superuser:
        messages.error(request, "Cannot deactivate system administrator accounts.")
        return redirect('admin_users')
        
    user_to_toggle.is_active = not user_to_toggle.is_active
    user_to_toggle.save()
    
    status = "activated" if user_to_toggle.is_active else "deactivated"
    messages.success(request, f"User {user_to_toggle.username} has been {status}.")
    return redirect('admin_users')

@admin_required
def admin_garden_requests_view(request):
    garden_requests = GardenImage.objects.all().order_by('-uploaded_at')
    flower_requests = FlowerRecommendation.objects.all().order_by('-created_at')
    
    return render(request, 'users/admin_garden_requests.html', {
        'garden_requests': garden_requests,
        'flower_requests': flower_requests
    })

@admin_required
def admin_layouts_view(request):
    layouts = LayoutRecommendation.objects.select_related('garden_image').all().order_by('-created_at')
    
    return render(request, 'users/admin_layouts.html', {
        'layouts': layouts
    })

@admin_required
def admin_analytics_view(request):
    # System Usage Stats
    total_users = User.objects.count()
    total_gardens = GardenImage.objects.count()
    total_layouts = LayoutRecommendation.objects.count()
    total_leaf_scans = LeafAnalysis.objects.count()
    
    # Advanced Stats
    # 1. Popular Garden Styles
    style_preference_counts = FlowerRecommendation.objects.values('style_preference').annotate(count=Count('style_preference')).order_by('-count')
    
    # 2. Common Diseases Detected
    disease_counts = LeafAnalysis.objects.filter(is_processed=True).values('disease_name').annotate(count=Count('disease_name')).order_by('-count')
    
    # 3. Garden Sizes (Simple distribution)
    # Since garden_size is a charfield, this might be messy, but let's try
    
    return render(request, 'users/admin_analytics.html', {
        'total_users': total_users,
        'total_gardens': total_gardens,
        'total_layouts': total_layouts,
        'total_leaf_scans': total_leaf_scans,
        'style_preference_counts': style_preference_counts,
        'disease_counts': disease_counts,
    })
