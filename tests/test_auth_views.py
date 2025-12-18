def test_register_page_loads(client):
    res = client.get("/users/register")
    assert res.status_code == 200

def test_login_page_loads(client):
    res = client.get("/users/login")
    assert res.status_code == 200
