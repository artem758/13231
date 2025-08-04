def register_user(user_id: str, device_info: dict) -> dict:
    user_profile = {
        "id": user_id,
        "fingerprint": device_info.get("fingerprint", "unknown"),
        "settings": {
            "theme": "dark",
            "lang": "ru"
        }
    }
    # 💾 Здесь можно добавить сохранение в файл или кэш
    print(f"✅ Пользователь зарегистрирован: {user_profile}")
    return {
        "status": "ok",
        "message": "✅ Регистрация завершена"
    }
