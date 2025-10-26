import json
from typing import List, Dict, Any

"""
JSON 格式说明（来自 bilibili 搜索接口保存的文件）：
- 顶层：{"code": 0, "message": "0", "ttl": 1, "data": {...}}
- data 内包含：
  - pager: 分页信息
  - bgm: 列表，每个元素是一个歌曲对象，常见键有：
    - sid: 歌曲的唯一 ID（整数）
    - name: 歌曲名称（字符串）
    - 其他如 musicians、duration 等
因此，所有歌曲条目位于 data.bgm（List[Dict]）。
"""


def load_json(file_path: str) -> Dict[str, Any]:
    """读取 JSON 文件并返回字典。"""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def extract_sids(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    从已加载的 JSON 数据中提取每个歌曲的 sid 与名称。
    返回形如 [{"sid": 123, "name": "xxx"}, ...] 的列表。
    """
    results: List[Dict[str, Any]] = []
    bgm_list = data.get("data", {}).get("bgm", [])
    if isinstance(bgm_list, list):
        for item in bgm_list:
            if not isinstance(item, dict):
                continue
            sid = item.get("sid")
            name = item.get("name", "")
            if sid is not None:
                results.append({"sid": sid, "name": name})
    return results


def parse_sids_from_file(file_path: str) -> List[Dict[str, Any]]:
    """便捷函数：从给定 JSON 文件路径中解析并返回 sid 列表。"""
    data = load_json(file_path)
    return extract_sids(data)