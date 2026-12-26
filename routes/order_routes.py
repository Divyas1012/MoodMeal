from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from datetime import datetime
from extensions import db
from models.user import User

from models.mood import Order
from utils.map_service import MapService

order_bp = Blueprint('order', __name__)
map_service = MapService()

@order_bp.route('/order', methods=['POST'])
@login_required
def create_order():
    try:
        food_id = request.json.get('food_id')
        food_name = request.json.get('food_name')
        restaurant_name = request.json.get('restaurant_name', 'Premium Restaurant')
        
        order = Order(
            user_id=current_user.id,
            food_id=food_id,
            food_name=food_name,
            restaurant_name=restaurant_name,
            order_date=datetime.utcnow(),
            status='confirmed'
        )
        db.session.add(order)
        db.session.commit()
        
        return jsonify({'success': True, 'order_id': order.id})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@order_bp.route('/restaurants')
@login_required
def restaurants():
    food_name = request.args.get('food')
    latitude = request.args.get('lat')
    longitude = request.args.get('lng')
    
    restaurants = map_service.find_restaurants(food_name, latitude, longitude)
    return render_template('restaurants.html', restaurants=restaurants, food_name=food_name)