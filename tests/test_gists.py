import pytest

@pytest.mark.smoke
def test_create_and_fetch_gist(gist_api):
    # 1. Arrange
    description = "BarRaiser Interview Gist"
    files = {"hello.py": {"content": "print('Hello World')"}}

    # 2. Act
    create_resp = gist_api.create_gist(description, False, files)
    
    # 3. Assert
    assert create_resp.status_code == 201
    gist_id = create_resp.json()["id"]

    # Verify it exists
    fetch_resp = gist_api.get_gist(gist_id)
    assert fetch_resp.status_code == 200
    assert fetch_resp.json()["description"] == description

    # Clean up immediately to avoid lingering state
    gist_api.delete_gist(gist_id)

@pytest.mark.regression
def test_delete_gist(gist_api, created_gist_id):
    # Uses the fixture 'created_gist_id' to set up state
    
    # Act
    delete_resp = gist_api.delete_gist(created_gist_id)
    
    # Assert
    assert delete_resp.status_code == 204
    
    # Verify it's actually gone
    fetch_resp = gist_api.get_gist(created_gist_id)
    assert fetch_resp.status_code == 404