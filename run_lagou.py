"""
拉勾网爬虫 - 快速启动脚本
"""

from lagou_spider import LagouSpider
from data_storage import DataStorage
import lagou_config as config


def main():
    """主函数"""

    print("="*60)
    print(" "*15 + "拉勾网爬虫 - 快速启动")
    print("="*60)
    print()
    print("拉勾网优势：")
    print("  ✓ 专注互联网招聘")
    print("  ✓ 职位数据完整")
    print("  ✓ 无需登录")
    print("  ✓ 反爬虫较弱，适合学习")
    print()

    # 获取用户输入
    print("请输入搜索条件 (直接回车使用默认值):\n")

    keyword = input(f"职位关键词 [默认: Python]: ").strip()
    if not keyword:
        keyword = 'Python'

    print("\n可用城市:")
    print("北京、上海、广州、深圳、杭州、成都、南京、武汉、西安等")
    city = input("选择城市 [默认: 北京]: ").strip()
    if not city:
        city = '北京'

    pages_input = input("爬取页数 [默认: 3]: ").strip()
    pages = int(pages_input) if pages_input.isdigit() else 3

    # 确认信息
    print("\n" + "="*60)
    print("即将开始爬取，参数如下:")
    print(f"  关键词: {keyword}")
    print(f"  城市: {city}")
    print(f"  页数: {pages}")
    print(f"  预计获取: 约 {pages * 15} 个职位")
    print("="*60)

    confirm = input("\n确认开始? (y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return

    # 开始爬取
    print("\n开始爬取...\n")
    spider = LagouSpider()

    jobs = spider.crawl(
        keyword=keyword,
        city=city,
        pages=pages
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
            print(f"   要求: {job.get('work_year', 'N/A')} | {job.get('education', 'N/A')}")
            if job.get('position_advantage'):
                print(f"   亮点: {job.get('position_advantage', 'N/A')}")

        print("\n" + "="*60)
        print("完成！数据已保存到 data/ 目录")
        print(f"  - CSV: data/{config.STORAGE_CONFIG['csv_file']}")
        print(f"  - JSON: data/{config.STORAGE_CONFIG['json_file']}")
        print("="*60)

    else:
        print("\n未获取到数据")
        print("可能的原因:")
        print("1. 网络问题")
        print("2. 遇到了验证码（较少见）")
        print("3. 搜索关键词或城市不存在")
        print("\n建议: 检查网络连接，或更换搜索关键词")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断，程序退出")
    except Exception as e:
        print(f"\n发生错误: {e}")
        print("请查看 logs/lagou_spider.log 获取详细信息")
