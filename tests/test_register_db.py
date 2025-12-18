from app.users.models import User

def test_register_creates_user(client):
    res = client.post("users/register", data={
        "username": "testuser",
        "email": "test@ex.com",
        "password": "secret123",
        "confirm_password": "secret123",
    }, follow_redirects=True)

    assert res.status_code == 200
    u = User.query.filter_by(email="test@ex.com").first()
    assert u is not None
    assert u.username == "testuser"
