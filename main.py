import os
import glob
from ParseJson import parse_sids_from_file
from FromSidGetURL import get_bgm_url_by_sid
from Search import search_bilibili_bgm


def find_json_file(search_name: str = None) -> str:
    """查找搜索结果 JSON 文件。"""
    base_dir = os.path.dirname(__file__)
    
    # 如果指定了搜索名称，优先查找对应的文件
    if search_name:
        specific_file = os.path.join(base_dir, f"bilibili_search_{search_name}.json")
        if os.path.exists(specific_file):
            return specific_file
    
    # 查找所有 bilibili_search_*.json 文件
    pattern = os.path.join(base_dir, "bilibili_search_*.json")
    files = glob.glob(pattern)
    if files:
        # 按修改时间排序，返回最新的文件
        files.sort(key=os.path.getmtime, reverse=True)
        return files[0]
    
    raise FileNotFoundError("未找到搜索结果 JSON 文件，请先运行 Search.py 生成。")


def main():
    print("=== B站BGM搜索和解析工具 ===")
    print("1. 搜索新的BGM")
    print("2. 解析已有的搜索结果")
    
    choice = input("请选择操作 (1/2): ").strip()
    
    if choice == "1":
        # 搜索新BGM
        keyword = input("请输入要搜索的关键词: ").strip()
        if not keyword:
            print("搜索关键词不能为空！")
            return
            
        try:
            print("\n正在搜索...")
            json_path = search_bilibili_bgm(keyword)
            print(f"\n搜索完成！文件已保存为: {json_path}")
            
            # 询问是否立即解析结果
            parse_now = input("是否立即解析搜索结果？(y/n): ").strip().lower()
            if parse_now in ['y', 'yes', '是']:
                parse_and_display_results(json_path)
                
        except Exception as e:
            print(f"搜索失败: {e}")
            
    elif choice == "2":
        # 解析已有结果
        search_name = input("请输入搜索名称（留空则使用最新的搜索结果文件）: ").strip()
        search_name = search_name if search_name else None
        
        try:
            json_path = find_json_file(search_name)
            parse_and_display_results(json_path)
            
        except FileNotFoundError as e:
            print(f"错误: {e}")
            print("请先搜索BGM或确保搜索结果文件存在。")
    else:
        print("无效选择，请输入 1 或 2")


def parse_and_display_results(json_path: str):
    """解析并显示搜索结果"""
    try:
        items = parse_sids_from_file(json_path)
        print(f"\n解析文件: {os.path.basename(json_path)}，共 {len(items)} 条歌曲")
        print("-" * 80)
        
        for i, item in enumerate(items, 1):
            sid = item.get("sid")
            name = item.get("name", "")
            url = get_bgm_url_by_sid(int(sid)) if sid is not None else None
            print(f"{i:2d}. sid={sid} | name={name} | url={url or ''}")
            
    except Exception as e:
        print(f"解析失败: {e}")


if __name__ == "__main__":
    main()