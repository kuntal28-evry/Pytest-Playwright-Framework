def test_Api_get(playwright):
    request = playwright.request.new_context()
    response = request.get ("https://restful-booker.herokuapp.com/booking/1",
                            headers={"Accept": "application/json"})
    assert response.status == 200 
    response_body = response.json()
    assert response_body["firstname"] == "Sally"
    
    request.dispose()
    print("API GET test succefull")