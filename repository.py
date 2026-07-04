from models import db, User

class UserRepository:

    @staticmethod
    def get_all():

        return User.query.all()

    @staticmethod
    def create(name):

        user = User(name=name)

        db.session.add(user)
        db.session.commit()

        return user
