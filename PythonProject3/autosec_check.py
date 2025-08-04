import re
import logging

class AutoSecurityChecker:
    def __init__(self, debug=False):
        """
        Инициализация авто-проверки. Можно включить режим логирования.
        """
        self.logger = logging.getLogger("AutoSecurityChecker")
        if debug:
            logging.basicConfig(level=logging.DEBUG)

    def check_text(self, text: str) -> dict:
        """
        Проверяет входящий текст на потенциальные угрозы (SQL-инъекции, XSS, path-traversal).
        Возвращает словарь с флагами.
        """
        result = {
            "sql_injection": bool(re.search(r"(SELECT|INSERT|DELETE|DROP|UNION|--)", text, re.IGNORECASE)),
            "xss": bool(re.search(r"<script>|javascript:", text, re.IGNORECASE)),
            "path_traversal": bool("../" in text or "..\\" in text)
        }

        if any(result.values()):
            self.logger.debug(f"⚠️ Обнаружено подозрительное содержимое: {result}")

        return result

    def is_safe(self, text: str) -> bool:
        """
        Возвращает True, если текст прошёл все проверки.
        """
        flags = self.check_text(text)
        return not any(flags.values())

# Пример использования:
# sec = AutoSecurityChecker(debug=True)
# print(sec.is_safe("SELECT * FROM users"))
