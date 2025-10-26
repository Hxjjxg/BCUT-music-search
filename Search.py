import requests
import json
import os


def search_bilibili_bgm(keyword: str) -> str:
    """
    搜索B站BGM并保存结果到JSON文件
    
    Args:
        keyword: 搜索关键词
        
    Returns:
        str: 保存的JSON文件路径
        
    Raises:
        Exception: 当请求失败时抛出异常
    """
    url = "https://member.bilibili.com/x/material/bgm/bcut/search"
    
    # 请求参数
    params = {
        "ps": 40,
        "pn": 1,
        "kw": keyword,
        "mobi_app": "pc_bcut"
    }
    
    # 请求头
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip, deflate",
        "Version": "",
        "Agent-Name": "",
        "Agent": "",
        "Device-Id": "",
        "Device-Name": "",
        "Accept-Language": "zh-CN,en,*"
    }
    
    # 发送 GET 请求
    response = requests.get(url, headers=headers, params=params)
    
    print(f"搜索关键词: {keyword}")
    print(f"状态码: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        filename = f"bilibili_search_{keyword}.json"
        
        # 保存到文件
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        print(f"搜索结果已保存到文件: {filename}")
        return filename
    else:
        raise Exception(f"请求失败，状态码: {response.status_code}")


def main():
    """独立运行时的主函数"""
    keyword = input("请输入要搜索的关键词: ")
    try:
        search_bilibili_bgm(keyword)
    except Exception as e:
        print(f"搜索失败: {e}")


if __name__ == "__main__":
    main()
