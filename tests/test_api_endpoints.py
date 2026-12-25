def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json["status"] == "UP"


def test_get_books_endpoint(client):
    response = client.get("/api/books")

    assert response.status_code == 200
    assert len(response.json["books"]) == 2


def test_borrow_endpoint(client):
    response = client.post(
        "/api/borrow",
        json={
            "user_id": "U101",
            "book_id": "B001"
        }
    )

    assert response.status_code == 201
    assert response.json["status"] == "BORROWED"


def test_borrow_history_endpoint(client):
    borrow_response = client.post(
        "/api/borrow",
        json={
            "user_id": "U101",
            "book_id": "B001"
        }
    )

    assert borrow_response.status_code == 201

    history_response = client.get(
        "/api/borrow/history?user_id=U101"
    )

    assert history_response.status_code == 200
    assert history_response.json["total_records"] == 1
    assert history_response.json["history"][0]["user_id"] == "U101"
    assert history_response.json["history"][0]["status"] == "BORROWED"
