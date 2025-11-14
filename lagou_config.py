"""
拉勾网爬虫配置文件
"""

# 搜索配置
SEARCH_CONFIG = {
    'keyword': 'Python',  # 搜索关键词
    'city': '北京',  # 城市名称
    'page_limit': 10,  # 爬取页数限制
}

# 请求配置
REQUEST_CONFIG = {
    'timeout': 10,  # 请求超时时间（秒）
    'retry_times': 3,  # 重试次数
    'delay': 3,  # 请求间隔（秒）
}

# 拉勾网URL配置
LAGOU_URLS = {
    'base_url': 'https://www.lagou.com',
    'search_url': 'https://www.lagou.com/jobs/positionAjax.json',
}

# 城市列表
CITY_LIST = [
    '北京', '上海', '广州', '深圳', '杭州',
    '成都', '南京', '武汉', '西安', '厦门',
    '长沙', '苏州', '天津', '重庆', '郑州'
]

# 请求头配置
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.lagou.com/jobs/list_python',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'X-Requested-With': 'XMLHttpRequest',
    'Connection': 'keep-alive',
}

# 数据存储配置
STORAGE_CONFIG = {
    'data_dir': 'data',
    'csv_file': 'lagou_jobs.csv',
    'json_file': 'lagou_jobs.json',
}
