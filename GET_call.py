from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    request = p.request.new_context(
        base_url="https://dummyjson.com"
    )
    response = request.get("/products")
    print("Status:", response.status)
    print("Text:", response.json())

    assert response.status == 200
    json_data=response.json()


    request.dispose()
    