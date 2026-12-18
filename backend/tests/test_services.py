from app.models.incident import Incident


def test_cannot_delete_service_with_incidents(
    client,
    test_session_factory,
):
    create_response = client.post(
        "/api/v1/services",
        json={
            "name": "Payment Service",
            "description": "Handles payments",
        },
    )

    service_id = create_response.json()["id"]

    with test_session_factory() as db:
        incident = Incident(
            service_id=service_id,
            title="High CPU usage",
            priority="P1",
        )

        db.add(incident)
        db.commit()

    delete_response = client.delete(f"/api/v1/services/{service_id}")

    assert delete_response.status_code == 409
    assert delete_response.json()["detail"] == (
        "Cannot delete a service with existing incidents."
    )

    get_response = client.get(f"/api/v1/services/{service_id}")

    assert get_response.status_code == 200


def test_create_service(client):
    response = client.post(
        "/api/v1/services",
        json={
            "name": "Payment Service",
            "description": "Handles payment processing",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Payment Service"
    assert data["description"] == "Handles payment processing"
    assert data["id"] is not None
    assert data["created_at"] is not None


def test_create_duplicate_service(client):
    service_data = {
        "name": "Payment Service",
        "description": "Handles payment processing",
    }

    first_response = client.post(
        "/api/v1/services",
        json=service_data,
    )

    second_response = client.post(
        "/api/v1/services",
        json=service_data,
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == (
        "A service with this name already exists."
    )


def test_get_all_services(client):
    client.post(
        "/api/v1/services",
        json={
            "name": "Payment Service",
            "description": "Handles payments",
        },
    )

    client.post(
        "/api/v1/services",
        json={
            "name": "Auth Service",
            "description": "Handles authentication",
        },
    )

    response = client.get("/api/v1/services")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["name"] == "Payment Service"
    assert data[1]["name"] == "Auth Service"


def test_get_single_service(client):
    create_response = client.post(
        "/api/v1/services",
        json={
            "name": "Notification Service",
            "description": "Handles notifications",
        },
    )

    service_id = create_response.json()["id"]

    response = client.get(f"/api/v1/services/{service_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == service_id
    assert data["name"] == "Notification Service"


def test_get_nonexistent_service(client):
    response = client.get("/api/v1/services/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found."


def test_update_service(client):
    create_response = client.post(
        "/api/v1/services",
        json={
            "name": "Payment Service",
            "description": "Old description",
        },
    )

    service_id = create_response.json()["id"]

    update_response = client.put(
        f"/api/v1/services/{service_id}",
        json={
            "name": "Payment Processing Service",
            "description": "Updated description",
        },
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["id"] == service_id
    assert data["name"] == "Payment Processing Service"
    assert data["description"] == "Updated description"


def test_update_nonexistent_service(client):
    response = client.put(
        "/api/v1/services/9999",
        json={
            "name": "Unknown Service",
            "description": "Does not exist",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found."


def test_delete_service(client):
    create_response = client.post(
        "/api/v1/services",
        json={
            "name": "Temporary Service",
            "description": "Service to delete",
        },
    )

    service_id = create_response.json()["id"]

    delete_response = client.delete(f"/api/v1/services/{service_id}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""

    get_response = client.get(f"/api/v1/services/{service_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_service(client):
    response = client.delete("/api/v1/services/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found."
