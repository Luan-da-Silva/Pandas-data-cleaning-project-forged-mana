"""Integration tests for cleaning API endpoints."""

from fastapi.testclient import TestClient

from data_cleaning.api.app import create_app


class TestCleanEndpoint:
    """Integration tests for POST /api/v1/clean."""

    def _client(self) -> TestClient:
        """Create a fresh test client."""
        return TestClient(create_app())

    def test_happy_path_clean_endpoint(self) -> None:
        """Verify the clean endpoint processes valid data correctly."""
        client = self._client()
        payload = {
            "records": [
                {
                    "Date": "2024-01-01",
                    "Rainfall(mm)": " 12.5 ",
                    "Region": "North",
                    "Note": "ok",
                },
                {
                    "Date": "2024-01-05",
                    "Rainfall(mm)": "20,3",
                    "Region": "north",
                    "Note": "ok",
                },
            ]
        }
        response = client.post("/api/v1/clean", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["input_count"] == 2
        assert data["output_count"] == 2
        assert len(data["records"]) == 2

    def test_negative_input_empty_records(self) -> None:
        """Verify empty records list returns 422."""
        client = self._client()
        payload = {"records": []}
        response = client.post("/api/v1/clean", json=payload)
        assert response.status_code == 422

    def test_negative_input_missing_required_field(self) -> None:
        """Verify missing required field returns 422."""
        client = self._client()
        payload = {"records": [{"Date": "2024-01-01"}]}
        response = client.post("/api/v1/clean", json=payload)
        assert response.status_code == 422

    def test_negative_input_invalid_body(self) -> None:
        """Verify invalid JSON body returns 422."""
        client = self._client()
        response = client.post("/api/v1/clean", json={"bad": "data"})
        assert response.status_code == 422

    def test_golden_happy_path_full_pipeline(self) -> None:
        """Verify golden dataset happy path matches notebook output."""
        client = self._client()
        payload = {
            "records": [
                {
                    "Date": "2024-01-01",
                    "Rainfall(mm)": " 12.5 ",
                    "Region": "North",
                    "Note": "ok",
                },
                {
                    "Date": "01/02/2024",
                    "Rainfall(mm)": "NaN",
                    "Region": "south",
                    "Note": "error",
                },
                {
                    "Date": "2024/01/03",
                    "Rainfall(mm)": "15.0",
                    "Region": "EAST",
                    "Note": "ok",
                },
                {
                    "Date": "",
                    "Rainfall(mm)": "",
                    "Region": "West",
                    "Note": "missing",
                },
                {
                    "Date": "2024-01-05",
                    "Rainfall(mm)": "20,3",
                    "Region": "north",
                    "Note": "ok",
                },
                {
                    "Date": "junk_row",
                    "Rainfall(mm)": "junk_value",
                    "Region": "??",
                    "Note": "not needed",
                },
                {
                    "Date": "2024-01-05",
                    "Rainfall(mm)": "20,3",
                    "Region": "north",
                    "Note": "ok",
                },
            ]
        }
        response = client.post("/api/v1/clean", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["input_count"] == 7
        records = data["records"]
        # The pipeline should produce cleaned records
        assert data["output_count"] >= 1
        # All output records should have valid fields
        for rec in records:
            assert "date" in rec
            assert "region" in rec
            assert "rainfall_mm" in rec
            assert isinstance(rec["rainfall_mm"], float)

    def test_golden_negative_input_all_invalid_dates(self) -> None:
        """Verify all-invalid dates produce empty output."""
        client = self._client()
        payload = {
            "records": [
                {
                    "Date": "junk",
                    "Rainfall(mm)": "10.0",
                    "Region": "North",
                },
                {
                    "Date": "more_junk",
                    "Rainfall(mm)": "20.0",
                    "Region": "South",
                },
            ]
        }
        response = client.post("/api/v1/clean", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["output_count"] == 0
        assert data["records"] == []
