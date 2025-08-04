from core.auth import verify_token, generate_device_fingerprint
from core.settings import load_settings

def test_valid_token():
    settings = load_settings()
    valid_tokens = settings.get("valid_tokens", ["default123"])
    assert verify_token("default123", valid_tokens) == True
    assert verify_token("invalid_token", valid_tokens) == False
    print("✅ Тест token: пройден")

def test_device_fingerprint():
    device_info = {
        "imei": "1234567890",
        "android_id": "abc123",
        "model": "Pixel_5"
    }
    fingerprint = generate_device_fingerprint(device_info)
    assert isinstance(fingerprint, str) and len(fingerprint) == 64
    print("✅ Тест fingerprint: пройден")

if __name__ == "__main__":
    test_valid_token()
    test_device_fingerprint()
