from flaskblog import app, db
from flaskblog.models import User, Post

with app.app_context():
    # db.create_all()
    # print("Database created!")
    # print(User.query.all())
    user=User.query.first()
    print(user)
    print(user.password)