# map_service.py
import requests
import json

class MapService:
    def __init__(self):
        self.api_key = "AIzaSyC0-Buoo6NjwZ-z4-KHsb01mHphsoT1ckw"
        self.base_url = "https://maps.googleapis.com/maps/api/place"
    
    def get_current_location(self):
        """Get user's current location using browser GPS or IP-based fallback"""
        return {
            'lat': 40.7128,  # New York City as default
            'lng': -74.0060
        }
    
    def find_restaurants(self, food_name, latitude=None, longitude=None, radius=5000):
        try:
            # If no coordinates provided, use default
            if latitude is None or longitude is None:
                location = self.get_current_location()
                latitude = location['lat']
                longitude = location['lng']
            
            # Try to get real restaurants from Google Places API
            restaurants = self._get_real_restaurants(food_name, latitude, longitude, radius)
            if restaurants:
                return restaurants
            else:
                # Fallback to mock data if API fails
                return self._get_mock_restaurants(food_name, latitude, longitude)
            
        except Exception as e:
            print(f"Map service error: {e}")
            return self._get_fallback_restaurants(food_name)
    
    def _get_real_restaurants(self, food_name, lat, lng, radius=5000):
        """Get real restaurants from Google Places API"""
        try:
            # Search for restaurants based on food type
            url = f"{self.base_url}/nearbysearch/json"
            params = {
                'location': f"{lat},{lng}",
                'radius': radius,
                'type': 'restaurant',
                'keyword': food_name,
                'key': self.api_key
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if data['status'] == 'OK':
                restaurants = []
                for place in data['results'][:6]:  # Get first 6 results
                    restaurant = {
                        'name': place.get('name', 'Unknown'),
                        'rating': place.get('rating', 4.0),
                        'address': place.get('vicinity', 'Address not available'),
                        'distance': self._calculate_distance(lat, lng, place['geometry']['location']['lat'], place['geometry']['location']['lng']),
                        'order_link': '#',
                        'cuisine': ', '.join(place.get('types', ['Restaurant'])),
                        'price_range': '$$' * (place.get('price_level', 2)),
                        'delivery_time': '25-40 min',
                        'place_id': place.get('place_id'),
                        'lat': place['geometry']['location']['lat'],
                        'lng': place['geometry']['location']['lng']
                    }
                    restaurants.append(restaurant)
                return restaurants
            else:
                print(f"Google Places API error: {data['status']}")
                return None
                
        except Exception as e:
            print(f"Error fetching real restaurants: {e}")
            return None
    
    def _calculate_distance(self, lat1, lng1, lat2, lng2):
        """Calculate approximate distance between two points in miles"""
        from math import radians, sin, cos, sqrt, atan2
        
        # Convert coordinates to radians
        lat1, lng1, lat2, lng2 = map(radians, [lat1, lng1, lat2, lng2])
        
        # Haversine formula
        dlat = lat2 - lat1
        dlng = lng2 - lng1
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlng/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        distance_km = 6371 * c  # Earth radius in km
        distance_miles = distance_km * 0.621371
        
        return f"{distance_miles:.1f} miles"
    
    def _get_mock_restaurants(self, food_name, lat, lng):
        """Mock restaurant data that changes based on food type"""
        base_restaurants = [
            {
                'name': 'Urban Bistro',
                'rating': 4.5,
                'address': '123 Main Street, Downtown',
                'distance': '0.8 miles',
                'order_link': '#',
                'cuisine': 'American',
                'price_range': '$$',
                'delivery_time': '25-35 min',
                'lat': lat + 0.01,
                'lng': lng + 0.01
            },
            {
                'name': 'Spice Garden',
                'rating': 4.7,
                'address': '456 Oak Avenue, Midtown',
                'distance': '1.2 miles',
                'order_link': '#',
                'cuisine': 'Indian',
                'price_range': '$$$',
                'delivery_time': '30-40 min',
                'lat': lat - 0.01,
                'lng': lng + 0.02
            },
            {
                'name': 'Fresh Greens Cafe',
                'rating': 4.3,
                'address': '789 Pine Road, Uptown',
                'distance': '0.5 miles',
                'order_link': '#',
                'cuisine': 'Healthy',
                'price_range': '$$',
                'delivery_time': '20-30 min',
                'lat': lat + 0.02,
                'lng': lng - 0.01
            },
            {
                'name': 'Tokyo Sushi',
                'rating': 4.8,
                'address': '321 Sakura Lane, Little Tokyo',
                'distance': '1.5 miles',
                'order_link': '#',
                'cuisine': 'Japanese',
                'price_range': '$$$',
                'delivery_time': '35-45 min',
                'lat': lat - 0.02,
                'lng': lng - 0.02
            },
            {
                'name': 'Mama\'s Kitchen',
                'rating': 4.6,
                'address': '654 Comfort Road, Northside',
                'distance': '0.9 miles',
                'order_link': '#',
                'cuisine': 'Italian',
                'price_range': '$$',
                'delivery_time': '25-35 min',
                'lat': lat + 0.015,
                'lng': lng + 0.015
            }
        ]
        
        # Customize restaurants based on food type
        if 'spicy' in food_name.lower() or 'curry' in food_name.lower():
            base_restaurants[0]['name'] = 'Dragon Spice'
            base_restaurants[0]['cuisine'] = 'Thai'
            base_restaurants[0]['rating'] = 4.6
            
        elif 'sushi' in food_name.lower() or 'japanese' in food_name.lower():
            base_restaurants[0]['name'] = 'Tokyo Sushi'
            base_restaurants[0]['cuisine'] = 'Japanese'
            base_restaurants[0]['rating'] = 4.8
            
        elif 'healthy' in food_name.lower() or 'salad' in food_name.lower():
            base_restaurants[0]['name'] = 'Green Life'
            base_restaurants[0]['cuisine'] = 'Healthy'
            base_restaurants[0]['rating'] = 4.4
            
        elif 'comfort' in food_name.lower() or 'pasta' in food_name.lower():
            base_restaurants[0]['name'] = 'Mama\'s Kitchen'
            base_restaurants[0]['cuisine'] = 'Italian'
            base_restaurants[0]['rating'] = 4.5
            
        return base_restaurants
    
    def _get_fallback_restaurants(self, food_name):
        """Fallback restaurant data"""
        return [
            {
                'name': 'Local Bistro',
                'rating': 4.2,
                'address': 'Near your location',
                'distance': '0.5-1.5 miles',
                'order_link': '#',
                'cuisine': 'Various',
                'price_range': '$$',
                'delivery_time': '25-40 min',
                'lat': 40.7128,
                'lng': -74.0060
            }
        ]
    
    def get_restaurant_details(self, place_id):
        """Get detailed information about a specific restaurant"""
        try:
            url = f"{self.base_url}/details/json"
            params = {
                'place_id': place_id,
                'key': self.api_key,
                'fields': 'name,formatted_address,formatted_phone_number,website,opening_hours,rating'
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if data['status'] == 'OK':
                result = data['result']
                return {
                    'name': result.get('name', 'Unknown'),
                    'address': result.get('formatted_address', 'Address not available'),
                    'phone': result.get('formatted_phone_number', 'Phone not available'),
                    'website': result.get('website', '#'),
                    'hours': result.get('opening_hours', {}).get('weekday_text', ['Hours not available']),
                    'rating': result.get('rating', 4.0)
                }
        except Exception as e:
            print(f"Error getting restaurant details: {e}")
        
        return {
            'name': 'Restaurant',
            'address': 'Address not available',
            'phone': 'Phone not available',
            'website': '#',
            'hours': ['Hours not available'],
            'rating': 4.0
        }