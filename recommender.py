# recommender.py
import random

class FoodRecommender:
    def __init__(self):
        self.mood_food_map = {
            'sad': ['chocolate', 'pasta', 'ice cream', 'comfort food', 'soup', 'mac and cheese', 'mashed potatoes'],
            'happy': ['sushi', 'salad', 'fruit', 'smoothie', 'healthy food', 'grilled chicken', 'quinoa bowl'],
            'angry': ['spicy food', 'chili', 'curry', 'bold flavors', 'hot wings', 'szechuan cuisine', 'tacos'],
            'anxious': ['tea', 'chamomile', 'lavender', 'comfort food', 'oatmeal', 'yogurt', 'banana'],
            'tired': ['coffee', 'energy food', 'nuts', 'protein', 'energy bars', 'green smoothie', 'eggs'],
            'neutral': ['balanced meal', 'varied cuisine', 'sandwich', 'soup', 'grilled fish', 'rice bowl'],
            'stressed': ['dark chocolate', 'berries', 'nuts', 'avocado', 'salmon', 'green tea', 'whole grains'],
            'surprised': ['exotic cuisine', 'fusion food', 'sushi', 'tapas', 'molecular gastronomy'],
            'disgusted': ['clean food', 'simple salad', 'steamed vegetables', 'clear soup', 'bland food']
        }
        
        self.food_details = {
            'chocolate': {
                'name': 'Artisan Dark Chocolate',
                'description': 'Premium dark chocolate with 70% cocoa content',
                'health_benefits': 'Rich in antioxidants, improves heart health, boosts mood',
                'mood_impact': 'Dark chocolate increases serotonin and endorphin levels, reducing stress and promoting happiness',
                'image': '/static/images/chocolate.jpg',
                'category': 'dessert',
                'id': 1
            },
            'pasta': {
                'name': 'Truffle Mushroom Pasta',
                'description': 'Creamy pasta with wild mushrooms and black truffle',
                'health_benefits': 'Good source of carbohydrates for energy, contains essential nutrients',
                'mood_impact': 'Comfort food that releases serotonin, providing immediate mood lift',
                'image': '/static/images/pasta.jpg',
                'category': 'main course',
                'id': 2
            },
            'sushi': {
                'name': 'Premium Sushi Platter',
                'description': 'Fresh sushi with salmon, tuna, and avocado',
                'health_benefits': 'Rich in omega-3, protein, and essential nutrients',
                'mood_impact': 'Omega-3 fatty acids support brain health and improve mood stability',
                'image': '/static/images/sushi.jpg',
                'category': 'main course',
                'id': 3
            },
            'salad': {
                'name': 'Mediterranean Salad',
                'description': 'Fresh greens with olives, feta, and olive oil',
                'health_benefits': 'Packed with vitamins, minerals, and healthy fats',
                'mood_impact': 'Nutrient-rich foods support overall brain function and emotional balance',
                'image': '/static/images/salad.jpg',
                'category': 'appetizer',
                'id': 4
            },
            'ice cream': {
                'name': 'Gourmet Vanilla Ice Cream',
                'description': 'Creamy vanilla bean ice cream with real vanilla',
                'health_benefits': 'Provides calcium and instant energy',
                'mood_impact': 'Comfort food that triggers positive memories and happiness',
                'image': '/static/images/icecream.jpg',
                'category': 'dessert',
                'id': 5
            },
            'soup': {
                'name': 'Hearty Chicken Soup',
                'description': 'Traditional chicken soup with vegetables and herbs',
                'health_benefits': 'Hydrating, easy to digest, rich in nutrients',
                'mood_impact': 'Warm, comforting food that provides emotional security',
                'image': '/static/images/soup.jpg',
                'category': 'appetizer',
                'id': 6
            },
            'spicy food': {
                'name': 'Spicy Thai Curry',
                'description': 'Aromatic Thai curry with coconut milk and spices',
                'health_benefits': 'Boosts metabolism, contains anti-inflammatory properties',
                'mood_impact': 'Spicy foods release endorphins, providing natural mood elevation',
                'image': '/static/images/curry.jpg',
                'category': 'main course',
                'id': 7
            },
            'tea': {
                'name': 'Calming Herbal Tea',
                'description': 'Soothing blend of chamomile and lavender',
                'health_benefits': 'Reduces anxiety, promotes relaxation, aids digestion',
                'mood_impact': 'Warm beverages have a calming effect on the nervous system',
                'image': '/static/images/tea.jpg',
                'category': 'beverage',
                'id': 8
            },
            'coffee': {
                'name': 'Specialty Coffee',
                'description': 'Premium coffee with rich aroma and flavor',
                'health_benefits': 'Increases alertness, improves focus, contains antioxidants',
                'mood_impact': 'Caffeine provides immediate energy boost and mental clarity',
                'image': '/static/images/coffee.jpg',
                'category': 'beverage',
                'id': 9
            },
            'smoothie': {
                'name': 'Energy Green Smoothie',
                'description': 'Nutrient-packed smoothie with greens and fruits',
                'health_benefits': 'Rich in vitamins, minerals, and antioxidants',
                'mood_impact': 'Provides sustained energy and supports overall well-being',
                'image': '/static/images/smoothie.jpg',
                'category': 'beverage',
                'id': 10
            }
        }
    
    def get_recommendations(self, mood):
        food_types = self.mood_food_map.get(mood, ['balanced meal'])
        recommendations = []
        
        for food_type in food_types[:4]:  # Get first 4 food types for the mood
            if food_type in self.food_details:
                food_info = self.food_details[food_type].copy()
                recommendations.append(food_info)
            else:
                # Create a generic food entry if not in details
                recommendations.append({
                    'name': food_type.title(),
                    'description': f'Delicious {food_type} to match your mood',
                    'health_benefits': 'Nutritionally balanced meal',
                    'mood_impact': f'Perfect for when you\'re feeling {mood}',
                    'image': '/static/images/default.jpg',
                    'category': 'main course',
                    'id': random.randint(100, 999)
                })
        
        # If no specific foods found, provide generic recommendations
        if not recommendations:
            recommendations = [
                {
                    'name': 'Balanced Meal',
                    'description': 'A well-rounded nutritious meal',
                    'health_benefits': 'Provides essential nutrients for overall health',
                    'mood_impact': 'Supports stable mood and energy levels',
                    'image': '/static/images/default.jpg',
                    'category': 'main course',
                    'id': 1000
                }
            ]
        
        return recommendations
    
    def get_food_details(self, food_id):
        for food_type, details in self.food_details.items():
            if details['id'] == food_id:
                return details
        return None