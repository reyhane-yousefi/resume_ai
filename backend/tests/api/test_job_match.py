from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.jobs.router import router as jobs_router

def test_job_match_endpoint(client: TestClient):
    response = client.post(
        "/jobs/match/1",
        params={
            "job_url": "https://example.com/test-job",
        },
    )

    assert response.status_code in [200, 400, 404]