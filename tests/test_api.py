def signup(client, username):
    return client.post(
        "/signup",
        json={"username": username, "password": "secret123", "password_confirmation": "secret123"},
    )


EXPENSE = {"title": "Lunch", "amount": 350, "category": "Food"}


def test_auth_flow(make_client):
    client = make_client()
    assert client.get("/check_session").status_code == 401
    assert signup(client, "andy").status_code == 201
    assert client.get("/check_session").json["username"] == "andy"
    assert client.delete("/logout").status_code == 204
    assert client.get("/check_session").status_code == 401

    login = client.post("/login", json={"username": "andy", "password": "secret123"})
    assert login.status_code == 200


def test_duplicate_username(make_client):
    signup(make_client(), "andy")
    assert signup(make_client(), "andy").status_code == 422


def test_crud_and_pagination(make_client):
    client = make_client()
    signup(client, "andy")

    for _ in range(3):
        assert client.post("/expenses", json=EXPENSE).status_code == 201

    page = client.get("/expenses?page=2&per_page=2").json
    assert len(page["expenses"]) == 1
    assert page["total_pages"] == 2

    assert client.patch("/expenses/1", json={"amount": 400}).json["amount"] == 400
    assert client.patch("/expenses/1", json={"amount": -1}).status_code == 422
    assert client.delete("/expenses/1").status_code == 204
    assert client.get("/expenses/1").status_code == 404


def test_users_cannot_touch_each_others_records(make_client):
    owner, other = make_client(), make_client()
    signup(owner, "owner")
    signup(other, "other")
    owner.post("/expenses", json=EXPENSE)

    assert other.get("/expenses").json["expenses"] == []
    assert other.get("/expenses/1").status_code == 404
    assert other.patch("/expenses/1", json={"title": "x"}).status_code == 404
    assert other.delete("/expenses/1").status_code == 404
    assert make_client().get("/expenses").status_code == 401
