import requests
from typing import Optional, Dict, Any

# 参考 curl 示例的请求头，尽量与浏览器一致
HEADERS: Dict[str, str] = {
    "User-Agent": "Mozilla/5.0",
    "Connection": "Keep-Alive",
    "Accept-Encoding": "gzip, deflate",
    "Version": "",
    "Agent-Name": "",
    "Agent": "",
    "Device-Id": "",
    "Device-Name": "",
    "Accept-Language": "zh-CN,en,*",
}

BASE_URL = "https://member.bilibili.com/x/material/bgm/play"


def get_bgm_url_by_sid(sid: int, timeout: float = 10.0) -> Optional[str]:
    """
    通过 sid 请求播放地址（URL）。
    返回 URL 字符串，如果未找到或请求失败则返回 None。
    """
    params = {"sid": sid, "mobi_app": "pc_bcut"}
    try:
        resp = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=timeout)
        resp.raise_for_status()
        data: Any = resp.json()
        # 返回结构示例：{"code":0, "data": {"play_url": "..."}}
        if isinstance(data, dict):
            payload = data.get("data", data)
            if isinstance(payload, dict):
                # 优先尝试新的键名 play_url，其次兼容其他可能的键
                for key in ("play_url", "url", "playurl", "src"):
                    val = payload.get(key)
                    if isinstance(val, str) and val:
                        # 去除可能存在的包裹反引号和空白
                        cleaned = val.strip().strip('`').strip()
                        return cleaned if cleaned else None
        return None
    except Exception:
        return None