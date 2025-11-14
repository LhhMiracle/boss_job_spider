"""
简单测试 - 爬取1页数据
"""

from boss_spider import BossSpider
from data_storage import DataStorage
import config

def run_simple_test():
    """运行简单测试"""

    print("="*60)
    print("开始测试 Boss直聘爬虫")
    print("="*60)
    print()
    print("测试参数：")
    print("  - 关键词: Python开发")
    print("  - 城市: 北京")
    print("  - 页数: 1")
    print("  - 获取详情: 否（只获取列表信息，速度快）")
    print()
    print("正在启动爬虫...")
    print("="*60)
    print()

    spider = BossSpider()

    # 爬取1页数据，不获取详情
    jobs = spider.crawl(
        keyword='Python开发',
        city_code=config.CITY_CODES['北京'],
        pages=1,
        get_detail=False  # 不获取详情页，速度快
    )

    if jobs:
        print()
        print("="*60)
        print(f"爬取成功！共获取 {len(jobs)} 个职位")
        print("="*60)
        print()

        # 显示前3个职位
        print("前3个职位预览：")
        print()
        for i, job in enumerate(jobs[:3], 1):
            print(f"{i}. {job.get('job_name', 'N/A')}")
            print(f"   公司: {job.get('company_name', 'N/A')}")
            print(f"   薪资: {job.get('salary', 'N/A')}")
            print(f"   地点: {job.get('location', 'N/A')}")
            print(f"   经验: {job.get('experience', 'N/A')} | 学历: {job.get('education', 'N/A')}")
            print()

        # 保存数据
        print("正在保存数据...")
        spider.save_data(format='all')

        # 显示统计
        storage = DataStorage()
        storage.print_statistics(jobs)

        print("测试完成！")
        print(f"数据已保存到:")
        print(f"  - data/{config.STORAGE_CONFIG['csv_file']}")
        print(f"  - data/{config.STORAGE_CONFIG['json_file']}")

    else:
        print()
        print("="*60)
        print("未获取到数据")
        print("="*60)
        print()
        print("可能的原因：")
        print("1. 需要登录Boss直聘")
        print("2. 触发了验证码")
        print("3. 网络问题")
        print("4. 网站结构发生变化")
        print()
        print("建议查看 logs/spider.log 获取详细信息")

if __name__ == '__main__':
    run_simple_test()
