from app.extensions import db, bcrypt
from app.users.models import User

def create_user():
    hashed = bcrypt.generate_password_hash("secret123").decode("utf-8")
    return User(username="u1", email="u1@ex.com", password=hashed)

def test_login_logout_flow(app, client):
    with app.app_context():
        u = create_user()
        db.session.add(u)
        db.session.commit()

    # login
    res = client.post("users/login", data={
        "email": "u1@ex.com",
        "password": "secret123"
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Account" in res.data or b"Username" in res.data

    # logout
    res = client.get("users/logout", follow_redirects=True)
    assert res.status_code == 200
