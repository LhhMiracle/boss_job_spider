"""
Boss直聘爬虫配置文件
"""

# 搜索配置
SEARCH_CONFIG = {
    'keyword': 'Python开发',  # 搜索关键词
    'city': '101010100',  # 城市代码，101010100=北京，101020100=上海，101280100=广州
    'page_limit': 10,  # 爬取页数限制
}

# 请求配置
REQUEST_CONFIG = {
    'timeout': 10,  # 请求超时时间（秒）
    'retry_times': 3,  # 重试次数
    'delay': 2,  # 请求间隔（秒）
}

# 浏览器配置
BROWSER_CONFIG = {
    'headless': True,  # 无头模式
    'window_size': (1920, 1080),
}

# 数据存储配置
STORAGE_CONFIG = {
    'data_dir': 'data',
    'csv_file': 'boss_jobs.csv',
    'json_file': 'boss_jobs.json',
}

# Boss直聘URL配置
BOSS_URLS = {
    'base_url': 'https://www.zhipin.com',
    'search_url': 'https://www.zhipin.com/web/geek/job',
}

# 城市代码映射
CITY_CODES = {
    '北京': '101010100',
    '上海': '101020100',
    '广州': '101280100',
    '深圳': '101280600',
    '杭州': '101210100',
    '成都': '101270100',
    '南京': '101190100',
    '武汉': '101200100',
    '西安': '101110100',
}
