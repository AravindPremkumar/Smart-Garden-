import random

def get_dummy_garden_analysis():
    return {
        "empty_spaces": [
            {"x": 20, "y": 30, "w": 15, "h": 15, "label": "Pot Zone A"},
            {"x": 60, "y": 45, "w": 20, "h": 20, "label": "Soil Patch B"}
        ],
        "sunlight_areas": [
            {"x": 10, "y": 10, "w": 40, "h": 80, "intensity": "Full Sun"},
            {"x": 50, "y": 10, "w": 40, "h": 80, "intensity": "Partial Shade"}
        ],
        "planting_zones": [
            {"x": 25, "y": 35, "type": "Succulents", "suitability": 95},
            {"x": 70, "y": 55, "type": "Leafy Greens", "suitability": 88}
        ]
    }

def get_dummy_leaf_analysis():
    diseases = [
        {
            "disease_name": "Leaf Blight",
            "severity": "High",
            "treatment": "Remove infected leaves immediately and ensure proper spacing for airflow. Use a copper-based fungicide to prevent spread.",
            "suggestions": {"fert": "Minimize nitrogen during active blight.", "water": "Avoid overhead watering; water at the soil level."}
        },
        {
            "disease_name": "Powdery Mildew",
            "severity": "Medium",
            "treatment": "Wipe leaves with a mixture of water and baking soda or neem oil. Increase sunlight exposure if possible.",
            "suggestions": {"fert": "Apply a balanced organic feed.", "water": "Water early in the day to allow foliage to dry."}
        },
        {
            "disease_name": "Yellowing (Chlorosis)",
            "severity": "Low",
            "treatment": "Check soil pH levels as it may be too high. Ensure the plant is not sitting in waterlogged soil.",
            "suggestions": {"fert": "Add Iron or Magnesium supplements.", "water": "Reduce watering frequency; let soil dry out."}
        },
        {
            "disease_name": "Nutrient Deficiency",
            "severity": "Medium",
            "treatment": "Identify the specific missing nutrient (usually Nitrogen or Potassium). Repot with fresh, nutrient-rich soil.",
            "suggestions": {"fert": "Use a slow-release N-P-K fertilizer.", "water": "Deep water once a week to help nutrient uptake."}
        },
        {
            "disease_name": "Fungal Infection",
            "severity": "Critical",
            "treatment": "Quarantine the plant. Remove extensively damaged parts and treat with a broad-spectrum fungicide.",
            "suggestions": {"fert": "Hold off on fertilizer until recovery.", "water": "Keep the environment dry and well-ventilated."}
        },
        {
            "disease_name": "Healthy Leaf",
            "severity": "Safe",
            "treatment": "No treatment needed. Your plant is thriving!",
            "suggestions": {"fert": "Maintain current fertilization schedule.", "water": "Monitor soil moisture regularly."}
        }
    ]
    return random.choice(diseases)

def get_dummy_layout_recommendation():
    return {
        "flower_placements": [
            {"x": 25, "y": 40, "name": "Marigold", "color": "#fbbf24", "height": "Short"},
            {"x": 50, "y": 20, "name": "Lavender", "color": "#a78bfa", "height": "Medium"},
            {"x": 75, "y": 10, "name": "Sunflower", "color": "#facc15", "height": "Tall"}
        ],
        "height_arrangement": {
            "back": ["Sunflower", "Hollyhock"],
            "middle": ["Lavender", "Salvia"],
            "front": ["Marigold", "Petunia"]
        },
        "color_scheme": {
            "title": "Sunset Glow",
            "primary": "#fbbf24",
            "complementary": "#f87171",
            "colors": ["#fbbf24", "#f87171", "#a78bfa"]
        },
        "seasonal_charts": [
            {"season": "Spring", "flowers": ["Tulips", "Daffodils"]},
            {"season": "Summer", "flowers": ["Zinnias", "Sunflowers"]},
            {"season": "Autumn", "flowers": ["Mums", "Aster"]}
        ]
    }

def get_dummy_care_recommendations(leaf, color, soil):
    recommendations = []
    
    if leaf == 'Wilting':
        recommendations.append("Your plant is wilting. Check if it's due to underwatering or extreme heat.")
    elif leaf == 'Spotted':
        recommendations.append("The spots might indicate a fungal or bacterial infection. Keep leaves dry.")
        
    if color == 'Yellow':
        recommendations.append("Yellowing leaves often suggest overwatering or a lack of nitrogen.")
    elif color == 'Brown':
        recommendations.append("Brown edges often mean low humidity or fertilizer burn.")
        
    if soil == 'Very Dry':
        recommendations.append("URGENT: Your soil is parched. A deep soak is required immediately.")
    elif soil == 'Dry':
        recommendations.append("Time to water! The soil surface has dried out.")
    else:
        recommendations.append("Soil moisture levels look good. Avoid overwatering.")
        
    if not recommendations:
        recommendations.append("Your plant appears to be in great condition! Keep up the good work.")
        
    return {
        "status": "Healthy" if leaf == 'Healthy' and color == 'Dark Green' else "Needs Attention",
        "tips": recommendations,
        "next_step": "Monitor progress for 3 days."
    }

def get_dummy_budget_calculation(flower_count, style='Budget'):
    prices = {
        'Budget': {'plant': 8.0, 'soil': 6.0, 'fert': 10.0, 'pot': 5.0},
        'Minimal': {'plant': 15.0, 'soil': 10.0, 'fert': 15.0, 'pot': 20.0},
        'Colorful': {'plant': 12.0, 'soil': 8.0, 'fert': 12.0, 'pot': 12.0},
        'Luxury': {'plant': 45.0, 'soil': 20.0, 'fert': 30.0, 'pot': 85.0}
    }

    selected = prices.get(style, prices['Budget'])

    items = [
        {
            "name": f"Premium {style} Plants",
            "quantity": flower_count,
            "unit_price": selected['plant'],
            "total": flower_count * selected['plant'],
            "icon": "🌱"
        },
        {
            "name": "Enriched Potting Soil (20L)",
            "quantity": max(1, flower_count // 2),
            "unit_price": selected['soil'],
            "total": max(1, flower_count // 2) * selected['soil'],
            "icon": "📦"
        },
        {
            "name": f"{style} Blend Fertilizer",
            "quantity": 1,
            "unit_price": selected['fert'],
            "total": selected['fert'],
            "icon": "🧪"
        },
        {
            "name": f"Designer {style} Pots",
            "quantity": flower_count,
            "unit_price": selected['pot'],
            "total": flower_count * selected['pot'],
            "icon": "🏺"
        },
    ]

    if style in ['Luxury', 'Minimal']:
        items.append({
            "name": "Automatic Drip Kit",
            "quantity": 1,
            "unit_price": 45.0,
            "total": 45.0,
            "icon": "💧"
        })

    total_budget = sum(item["total"] for item in items)

    return {
        "shopping_list": items,
        "total_budget": total_budget,
        "currency": "$",
        "style": style
    }

def get_dummy_notifications():
    return [
        {
            'title': 'Morning Watering',
            'message': 'Your tomatoes need deep watering this morning before the heat peaks.',
            'type': 'Watering'
        },
        {
            'title': 'Spring Fertilizing',
            'message': 'Time to apply slow-release fertilizer to your perennials for the growing season.',
            'type': 'Fertilizing'
        },
        {
            'title': 'Rose Pruning',
            'message': 'Remove dead canes from your rose bushes to encourage new growth.',
            'type': 'Pruning'
        },
        {
            'title': 'Frost Warning',
            'message': 'Temperatures are dropping tonight. Cover sensitive plants!',
            'type': 'Seasonal'
        }
    ]