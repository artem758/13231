from fastapi import APIRouter, Request
from services.autosec_check import AutoSecurityChecker

router = APIRouter()
security = AutoSecurityChecker(debug=True)

@router.post("/verify")
async def verify_input(payload: dict, request: Request):
    text = payload.get("text", "")
    result = security.check_text(text)
    return {
        "safe": security.is_safe(text),
        "details": result,
        "source_ip": request.client.host
    }
