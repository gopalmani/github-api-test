import pytest
from api_clients.gist_client import GistClient
from utils.logger import logger

@pytest.fixture(scope="session")
def gist_api():
    """Provides a single instance of the client for all tests."""
    return GistClient()

@pytest.fixture(scope="function")
def created_gist_id(gist_api):
    """
    State Management: Creates a gist for a test, yields the ID, 
    and automatically deletes it after the test finishes (Teardown).
    """
    files = {"test_file.txt": {"content": "Hello BarRaiser!"}}
    response = gist_api.create_gist("Test Setup Gist", False, files)
    gist_id = response.json()["id"]
    
    yield gist_id  # Pass the ID to the test
    
    # Teardown: Clean up the data
    gist_api.delete_gist(gist_id)
    logger.info(f"TEARDOWN => Deleted Gist {gist_id}")

# --- MONITORING & OBSERVABILITY HOOK ---
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Intercepts test results. In a real environment, you would push 
    these metrics to Datadog/Sentry using their SDKs right here.
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call":
        test_name = item.name
        duration = report.duration
        status = report.outcome
        
        # Simulating sending a metric to a monitoring tool
        logger.warning(f"METRIC EMITTED: Test '{test_name}' finished in {duration:.2f}s with status: {status.upper()}")