"""
快速启动脚本 - 简单易用的爬虫启动工具
"""

from boss_spider import BossSpider
from data_storage import DataStorage
import config


def main():
    print("="*60)
    print(" "*15 + "Boss直聘爬虫 - 快速启动")
    print("="*60)

    # 获取用户输入
    print("\n请输入搜索条件 (直接回车使用默认值):\n")

    keyword = input(f"职位关键词 [默认: {config.SEARCH_CONFIG['keyword']}]: ").strip()
    if not keyword:
        keyword = config.SEARCH_CONFIG['keyword']

    # 显示可用城市
    print("\n可用城市:")
    for i, city in enumerate(config.CITY_CODES.keys(), 1):
        print(f"{i}. {city}", end="  ")
        if i % 5 == 0:
            print()
    print("\n")

    city_input = input("选择城市 [默认: 北京]: ").strip()
    if city_input and city_input in config.CITY_CODES:
        city_code = config.CITY_CODES[city_input]
        city_name = city_input
    else:
        city_code = config.CITY_CODES['北京']
        city_name = '北京'

    pages_input = input("爬取页数 [默认: 3]: ").strip()
    pages = int(pages_input) if pages_input.isdigit() else 3

    detail_input = input("是否获取详情页? (y/n) [默认: n]: ").strip().lower()
    get_detail = detail_input == 'y'

    # 确认信息
    print("\n" + "="*60)
    print("即将开始爬取，参数如下:")
    print(f"  关键词: {keyword}")
    print(f"  城市: {city_name}")
    print(f"  页数: {pages}")
    print(f"  获取详情: {'是' if get_detail else '否'}")
    print("="*60)

    confirm = input("\n确认开始? (y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return

    # 开始爬取
    print("\n开始爬取...\n")
    spider = BossSpider()

    jobs = spider.crawl(
        keyword=keyword,
        city_code=city_code,
        pages=pages,
        get_detail=get_detail
    )

    if jobs:
        # 保存数据
        print("\n保存数据...")
        spider.save_data(format='all')

        # 显示统计
        storage = DataStorage()
        storage.print_statistics(jobs)

        print("\n完成！数据已保存到 data/ 目录")
        print(f"  - CSV: data/{config.STORAGE_CONFIG['csv_file']}")
        print(f"  - JSON: data/{config.STORAGE_CONFIG['json_file']}")
    else:
        print("\n未获取到数据，请检查搜索条件或网络连接")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断，程序退出")
    except Exception as e:
        print(f"\n发生错误: {e}")
        print("请查看 logs/spider.log 获取详细信息")
