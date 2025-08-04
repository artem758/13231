def render_main_page(user_id: str) -> dict:
    return {
        "status": "ok",
        "message": f"👋 Добро пожаловать, {user_id}!",
        "options": [
            "📚 Библиотека",
            "🧠 Тест",
            "🎙️ Голос",
            "📷 Визуал",
            "⚙️ Настройки"
        ]
    }
