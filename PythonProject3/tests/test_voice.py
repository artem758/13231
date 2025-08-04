from modules.voice.xtts_engine import synthesize

def test_speech():
    assert "Аудио" in synthesize("Тест")