from src.analyze import detect_risks


def test_detects_high_temperature_and_low_soil_moisture():
    result = detect_risks(32, 25)

    assert "High temperature detected" in result
    assert "Low soil moisture detected" in result

def test_no_risks_detected():
    result = detect_risks(25, 40)

    assert result == []


def test_boundary_values():
    result = detect_risks(30, 30)

    assert "High temperature detected" in result
    assert "Low soil moisture detected" not in result