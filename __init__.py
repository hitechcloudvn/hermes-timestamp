"""Live Timestamp plugin using pre_gateway_dispatch hook.

Plugin gắn dấu thời gian trực tiếp bằng hook pre_gateway_dispatch.
"""

from datetime import datetime


def _add_timestamp(event, **kwargs):
    """Prepend timestamp to user messages only.

    Chỉ gắn dấu thời gian cho tin nhắn của người dùng:

    - Bot messages pass through unchanged (return None) /
      Tin nhắn của bot đi qua nguyên vẹn (trả về None).
    - Slash commands pass through unchanged (return None) /
      Lệnh slash đi qua nguyên vẹn (trả về None).
    - User messages get [MM/DD HH:MM] prepended and stored in session DB /
      Tin nhắn người dùng được prepend [MM/DD HH:MM] và lưu vào DB phiên.
    """
    text = getattr(event, "text", None)
    if not text or text.startswith("/"):
        return None

    # Bot messages: pass through without timestamp (stored normally in DB)
    # Tin nhắn của bot: đi qua, không gắn dấu thời gian
    source = getattr(event, "source", None)
    if source and getattr(source, "is_bot", False):
        return None

    ts = datetime.now().strftime("%m/%d %H:%M")
    return {"action": "rewrite", "text": f"[{ts}]\n\n{text}"}


def register(ctx):
    """Register the pre_gateway_dispatch hook / Đăng ký hook pre_gateway_dispatch."""
    ctx.register_hook("pre_gateway_dispatch", _add_timestamp)
