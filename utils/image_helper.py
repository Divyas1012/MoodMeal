# utils/image_helper.py
import requests
import os
from flask import url_for

def get_food_image(food_name, use_api=True):
    """
    Get food image from Unsplash API or use local fallback
    
    Args:
        food_name (str): Name of the food
        use_api (bool): Whether to use Unsplash API
    
    Returns:
        str: Image URL
    """
    # First, check if we have a local image
    local_image = get_local_food_image(food_name)
    if local_image:
        return local_image
    
    # If no local image and API is enabled, try Unsplash
    if use_api:
        unsplash_image = get_unsplash_image(food_name)
        if unsplash_image:
            return unsplash_image
    
    # Fallback to placeholder
    return get_placeholder_image(food_name)

def get_local_food_image(food_name):
    """
    Check if we have a local image for the food
    """
    image_mapping = {
        'fresh buddha bowl': '/static/images/buddha-bowl.jpg',
        'tropical smoothie': '/static/images/tropical-smoothie.jpg',
        'rainbow salad': '/static/images/rainbow-salad.jpg',
        'creamy mac & cheese': '/static/images/mac-cheese.jpg',
        'chocolate lava cake': '/static/images/chocolate-cake.jpg',
        'grilled cheese sandwich': '/static/images/grilled-cheese.jpg',
        'spicy curry': '/static/images/curry.jpg',
        'sushi platter': '/static/images/sushi.jpg',
        'avocado toast': '/static/images/avocado-toast.jpg',
        'energy smoothie bowl': '/static/images/smoothie-bowl.jpg',
    }
    
    # Case insensitive search
    food_lower = food_name.lower()
    for key, image_path in image_mapping.items():
        if key in food_lower or food_lower in key:
            return image_path
    
    return None

def get_unsplash_image(food_name, api_key=None):
    """
    Get food image from Unsplash API
    
    You need to:
    1. Sign up at https://unsplash.com/developers
    2. Create an application
    3. Get your access key
    4. Add to environment variables
    """
    try:
        # Get API key from environment or use provided one
        access_key = api_key or os.getenv('UNSPLASH_ACCESS_KEY')
        
        if not access_key:
            print("Unsplash API key not found")
            return None
        
        response = requests.get(
            'https://api.unsplash.com/search/photos',
            params={
                'query': f'{food_name} food',
                'per_page': 1,
                'client_id': access_key
            },
            timeout=5  # 5 second timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            if data['results']:
                return data['results'][0]['urls']['regular']
        else:
            print(f"Unsplash API error: {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("Unsplash API timeout")
    except requests.exceptions.RequestException as e:
        print(f"Unsplash API error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    
    return None

def get_placeholder_image(food_name):
    """
    Get a themed placeholder image based on food type
    """
    # Map food categories to placeholder icons/colors
    food_categories = {
        'salad': {'icon': 'fa-leaf', 'color': 'from-green-400 to-emerald-600'},
        'smoothie': {'icon': 'fa-glass-whiskey', 'color': 'from-orange-400 to-red-500'},
        'bowl': {'icon': 'fa-bowl-food', 'color': 'from-yellow-400 to-orange-500'},
        'cake': {'icon': 'fa-cake-candles', 'color': 'from-pink-400 to-purple-500'},
        'pasta': {'icon': 'fa-plate-wheat', 'color': 'from-yellow-300 to-amber-500'},
        'sandwich': {'icon': 'fa-bread-slice', 'color': 'from-amber-400 to-orange-500'},
        'soup': {'icon': 'fa-bowl-rice', 'color': 'from-red-400 to-orange-500'},
        'default': {'icon': 'fa-utensils', 'color': 'from-gold to-dark-gold'}
    }
    
    food_lower = food_name.lower()
    
    # Find matching category
    category = 'default'
    for cat in food_categories:
        if cat in food_lower and cat != 'default':
            category = cat
            break
    
    return {
        'type': 'placeholder',
        'icon': food_categories[category]['icon'],
        'color': food_categories[category]['color'],
        'name': food_name
    }