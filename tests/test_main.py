def test_login_wrong_password(client):
    response = client.post("/auth/login", data={"username": "test@u.uz", "password": "wrong_password"})
    assert response.status_code == 401

def test_delete_product_unauthorized(client, buyer_token):
    # Buyer birovning mahsulotini o'chira olmasligi kerak
    headers = {"Authorization": f"Bearer {buyer_token}"}
    response = client.delete("/products/1", headers=headers)
    assert response.status_code == 403