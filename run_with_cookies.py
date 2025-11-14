"""
使用Cookie运行爬虫的测试脚本
"""

from boss_spider_with_cookies import BossSpiderWithCookies
from data_storage import DataStorage
import config
import os


def main():
    """主函数"""

    print("="*60)
    print("Boss直聘爬虫 - Cookie版本")
    print("="*60)
    print()

    # 检查cookie文件是否存在
    cookie_file = 'data/boss_cookies.json'
    if not os.path.exists(cookie_file):
        print("❌ 未找到cookie文件！")
        print()
        print("请先运行以下命令保存登录信息：")
        print("  python save_cookies.py")
        print()
        return

    print("✓ 找到cookie文件")
    print()

    # 获取用户输入
    print("请输入搜索条件:")
    print()

    keyword = input(f"职位关键词 [默认: Python开发]: ").strip()
    if not keyword:
        keyword = 'Python开发'

    print("\n可用城市: 北京、上海、广州、深圳、杭州、成都、南京、武汉、西安")
    city_input = input("选择城市 [默认: 北京]: ").strip()
    if city_input and city_input in config.CITY_CODES:
        city_code = config.CITY_CODES[city_input]
        city_name = city_input
    else:
        city_code = config.CITY_CODES['北京']
        city_name = '北京'

    pages_input = input("爬取页数 [默认: 2]: ").strip()
    pages = int(pages_input) if pages_input.isdigit() else 2

    # 确认信息
    print("\n" + "="*60)
    print("即将开始爬取，参数如下:")
    print(f"  关键词: {keyword}")
    print(f"  城市: {city_name}")
    print(f"  页数: {pages}")
    print("="*60)

    confirm = input("\n确认开始? (y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return

    # 开始爬取
    print("\n开始爬取...\n")
    spider = BossSpiderWithCookies()

    jobs = spider.crawl(
        keyword=keyword,
        city_code=city_code,
        pages=pages,
        get_detail=False
    )

    if jobs:
        # 保存数据
        print("\n保存数据...")
        spider.save_data(format='all')

        # 显示统计
        storage = DataStorage()
        storage.print_statistics(jobs)

        # 显示前5个职位
        print("\n职位预览（前5个）:")
        print("="*60)
        for i, job in enumerate(jobs[:5], 1):
            print(f"\n{i}. {job.get('job_name', 'N/A')}")
            print(f"   公司: {job.get('company_name', 'N/A')}")
            print(f"   薪资: {job.get('salary', 'N/A')}")
            print(f"   地点: {job.get('location', 'N/A')}")
            print(f"   要求: {job.get('experience', 'N/A')} | {job.get('education', 'N/A')}")

        print("\n" + "="*60)
        print("完成！数据已保存到 data/ 目录")
        print(f"  - CSV: data/{config.STORAGE_CONFIG['csv_file']}")
        print(f"  - JSON: data/{config.STORAGE_CONFIG['json_file']}")
        print("="*60)

    else:
        print("\n未获取到数据")
        print("可能的原因:")
        print("1. Cookie已过期，需要重新登录")
        print("2. 遇到了验证码")
        print("3. 网络问题")
        print("\n建议: 重新运行 python save_cookies.py 保存新的登录信息")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断，程序退出")
    except Exception as e:
        print(f"\n发生错误: {e}")
        print("请查看 logs/spider.log 获取详细信息")
