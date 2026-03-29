from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ads.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Advertisement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now())
    owner = db.Column(db.String(50), nullable=False)


with app.app_context():
    db.create_all()


@app.route('/advert', methods=['POST'])
def create_ad():
    data = request.json

    ad = Advertisement(
        title=data['title'],
        description=data['description'],
        owner=data['owner']
    )

    db.session.add(ad)
    db.session.commit()

    return jsonify({'id': ad.id}), 201


@app.route('/advert/<int:adv_id>', methods=['GET'])
def get_ad(adv_id):
    ad = Advertisement.query.get_or_404(adv_id)

    return jsonify({
        'id': ad.id,
        'title': ad.title,
        'description': ad.description,
        'created_at': ad.created_at,
        'owner': ad.owner
    })


@app.route('/advert/<int:adv_id>', methods=['DELETE'])
def delete_ad(adv_id):
    ad = Advertisement.query.get_or_404(adv_id)

    db.session.delete(ad)
    db.session.commit()

    return jsonify({'message': 'deleted'})


if __name__ == '__main__':
    app.run(debug=True)
