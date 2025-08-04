from modules.chat.dipseek_wrapper import DeepSeekWrapper

def test_query():
    bot = DeepSeekWrapper()
    assert "Ответ" in bot.query("Привет")