from modules.vision.yolo_handler import detect_objects

def test_detect():
    res = detect_objects("test.jpg")
    assert "person" in res