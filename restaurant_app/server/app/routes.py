from flask import Blueprint, request, jsonify, current_app
from firebase_admin import auth
import uuid
import os

main = Blueprint('main', __name__)

@main.route('/api/menu', methods=['GET', 'POST'])
def menu_items():
    db = current_app.config['db']
    if request.method == 'GET':
        items = []
        docs = db.collection('menu').stream()
        for doc in docs:
            items.append(doc.to_dict())
        return jsonify(items)
    
    elif request.method == 'POST':
        data = request.form
        file = request.files.get('image')
        
        if file:
            filename = f"menu/{uuid.uuid4()}{os.path.splitext(file.filename)[1]}"
            blob = current_app.config['bucket'].blob(filename)
            blob.upload_from_file(file)
            blob.make_public()
            image_url = blob.public_url
        else:
            image_url = None
            
        item = {
            'id': str(uuid.uuid4()),
            'name': data['name'],
            'category': data['category'],
            'price': float(data['price']),
            'description': data['description'],
            'image': image_url
        }
        
        db.collection('menu').document(item['id']).set(item)
        return jsonify(item), 201

@main.route('/api/orders', methods=['GET', 'POST'])
def orders():
    db = current_app.config['db']
    if request.method == 'GET':
        orders = []
        docs = db.collection('orders').stream()
        for doc in docs:
            orders.append(doc.to_dict())
        return jsonify(orders)
    
    elif request.method == 'POST':
        data = request.json
        order_id = str(uuid.uuid4())
        order = {
            'id': order_id,
            'customer': data['customer'],
            'items': data['items'],
            'total': data['total'],
            'status': 'pending',
            'created_at': firestore.SERVER_TIMESTAMP
        }
        
        db.collection('orders').document(order_id).set(order)
        return jsonify(order), 201

@main.route('/api/orders/<order_id>', methods=['PUT'])
def update_order(order_id):
    db = current_app.config['db']
    data = request.json
    db.collection('orders').document(order_id).update({
        'status': data['status']
    })
    return jsonify({'message': 'Order updated'}), 200
