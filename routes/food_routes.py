from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from datetime import datetime
from app import db
from models.mood import FoodHistory
from utils.recommender import FoodRecommender

food_bp = Blueprint('food', __name__)
food_recommender = FoodRecommender()

@food_bp.route('/get_recommendations', methods=['POST'])
@login_required
def get_recommendations():
    try:
        mood = request.json.get('mood')
        recommendations = food_recommender.get_recommendations(mood)
        
        # Save to food history
        for food in recommendations:
            food_history = FoodHistory(
                user_id=current_user.id,
                food_id=food['id'],
                food_name=food['name'],
                mood_before=mood,
                timestamp=datetime.utcnow()
            )
            db.session.add(food_history)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@food_bp.route('/food/<int:food_id>')
@login_required
def food_details(food_id):
    food = food_recommender.get_food_details(food_id)
    if food:
        return render_template('food.html', food=food)
    return "Food not found", 404