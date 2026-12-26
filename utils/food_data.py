# utils/food_data.py

def get_food_recommendations(mood):
    """
    Simple food recommendations based on mood
    """
    mood_foods = {
        'happy': [
            {'name': 'Fresh Buddha Bowl', 'description': 'Colorful healthy bowl'},
            {'name': 'Tropical Smoothie', 'description': 'Refreshing fruit blend'},
            {'name': 'Rainbow Salad', 'description': 'Mixed greens with veggies'}
        ],
        'sad': [
            {'name': 'Mac and Cheese', 'description': 'Creamy comfort food'},
            {'name': 'Chocolate Cake', 'description': 'Sweet treat'},
            {'name': 'Grilled Cheese', 'description': 'Warm and comforting'}
        ],
        'angry': [
            {'name': 'Spicy Curry', 'description': 'Bold and flavorful'},
            {'name': 'Hot Wings', 'description': 'Fiery and intense'},
            {'name': 'Szechuan Noodles', 'description': 'Spicy and satisfying'}
        ],
        'tired': [
            {'name': 'Energy Smoothie', 'description': 'Boost of energy'},
            {'name': 'Protein Bowl', 'description': 'Sustaining nutrition'},
            {'name': 'Green Juice', 'description': 'Natural energy lift'}
        ],
        'anxious': [
            {'name': 'Herbal Tea', 'description': 'Calming beverage'},
            {'name': 'Oatmeal', 'description': 'Comforting and warm'},
            {'name': 'Banana Smoothie', 'description': 'Soothing and nutritious'}
        ],
        'neutral': [
            {'name': 'Balanced Salad', 'description': 'Well-rounded meal'},
            {'name': 'Grilled Chicken', 'description': 'Lean protein'},
            {'name': 'Vegetable Stir Fry', 'description': 'Healthy and tasty'}
        ]
    }
    
    return mood_foods.get(mood, mood_foods['neutral'])