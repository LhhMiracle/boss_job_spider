"""
使用示例
"""

from boss_spider import BossSpider
from data_storage import DataStorage
import config


def example_1_basic():
    """示例1: 基本使用 - 使用默认配置"""
    print("示例1: 基本使用")

    spider = BossSpider()
    spider.crawl()  # 使用config.py中的默认配置
    spider.save_data(format='all')


def example_2_custom_search():
    """示例2: 自定义搜索参数"""
    print("\n示例2: 自定义搜索")

    spider = BossSpider()

    # 搜索深圳的Java开发职位
    spider.crawl(
        keyword='Java开发',
        city_code=config.CITY_CODES['深圳'],
        pages=5,
        get_detail=True
    )

    spider.save_data(format='all')


def example_3_multiple_cities():
    """示例3: 爬取多个城市的数据"""
    print("\n示例3: 多城市爬取")

    cities = ['北京', '上海', '深圳']
    all_jobs = []

    for city in cities:
        print(f"\n正在爬取 {city} 的职位...")
        spider = BossSpider()

        jobs = spider.crawl(
            keyword='前端开发',
            city_code=config.CITY_CODES[city],
            pages=3,
            get_detail=False  # 不获取详情，速度更快
        )

        all_jobs.extend(jobs)

    # 统一保存
    storage = DataStorage()
    storage.save_to_csv(all_jobs, 'multi_city_jobs.csv')
    storage.save_to_json(all_jobs, 'multi_city_jobs.json')
    storage.print_statistics(all_jobs)


def example_4_analyze_data():
    """示例4: 数据分析"""
    print("\n示例4: 数据分析")

    storage = DataStorage()

    # 加载已保存的数据
    data = storage.load_from_csv()

    if data:
        # 打印统计信息
        storage.print_statistics(data)
    else:
        print("没有找到数据文件，请先运行爬虫")


def example_5_targeted_search():
    """示例5: 针对性搜索 - 搜索特定技术栈"""
    print("\n示例5: 针对性搜索")

    keywords = ['Python', 'Django', 'Flask', 'FastAPI']
    all_jobs = []

    for keyword in keywords:
        print(f"\n正在搜索: {keyword}")
        spider = BossSpider()

        jobs = spider.crawl(
            keyword=keyword,
            city_code=config.CITY_CODES['北京'],
            pages=2,
            get_detail=True
        )

        all_jobs.extend(jobs)

    # 保存
    storage = DataStorage()
    storage.save_to_csv(all_jobs, 'python_stack_jobs.csv')
    storage.print_statistics(all_jobs)


def example_6_quick_overview():
    """示例6: 快速预览 - 只爬取列表，不获取详情"""
    print("\n示例6: 快速预览")

    spider = BossSpider()

    # 快速爬取，不获取详情页
    spider.crawl(
        keyword='AI算法',
        city_code=config.CITY_CODES['杭州'],
        pages=5,
        get_detail=False  # 不获取详情，速度更快
    )

    spider.save_data(format='csv')  # 只保存为CSV


if __name__ == '__main__':
    print("Boss直聘爬虫使用示例")
    print("="*50)

    # 选择要运行的示例
    print("\n可用的示例:")
    print("1. 基本使用 - 使用默认配置")
    print("2. 自定义搜索 - 自定义关键词和城市")
    print("3. 多城市爬取 - 爬取多个城市的数据")
    print("4. 数据分析 - 分析已保存的数据")
    print("5. 针对性搜索 - 搜索特定技术栈")
    print("6. 快速预览 - 快速爬取，不获取详情")

    choice = input("\n请选择要运行的示例 (1-6): ")

    examples = {
        '1': example_1_basic,
        '2': example_2_custom_search,
        '3': example_3_multiple_cities,
        '4': example_4_analyze_data,
        '5': example_5_targeted_search,
        '6': example_6_quick_overview,
    }

    if choice in examples:
        examples[choice]()
    else:
        print("无效的选择")
