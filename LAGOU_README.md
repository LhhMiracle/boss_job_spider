# 拉勾网爬虫使用指南

## 为什么选择拉勾网？

相比Boss直聘，拉勾网有以下优势：

✓ **无需登录** - 可以直接爬取数据
✓ **反爬虫较弱** - 适合学习爬虫技术
✓ **数据完整** - 职位信息详细丰富
✓ **API友好** - 使用Ajax接口，速度快
✓ **互联网岗位** - 专注互联网行业招聘

## 快速开始

### 方式1：交互式启动（推荐新手）

```bash
cd /Users/haihui/test/boss_job_spider
source venv/bin/activate
python run_lagou.py
```

然后根据提示输入：
- 职位关键词（如：Python、Java、前端）
- 城市（如：北京、上海）
- 爬取页数（建议3-5页）

### 方式2：直接运行主程序

```bash
python lagou_spider.py
```

### 方式3：自定义代码

```python
from lagou_spider import LagouSpider

spider = LagouSpider()
jobs = spider.crawl(
    keyword='Python',
    city='北京',
    pages=5
)
spider.save_data()
```

## 数据字段说明

爬取的数据包含以下字段：

- `job_name` - 职位名称
- `salary` - 薪资范围
- `company_name` - 公司全称
- `company_short_name` - 公司简称
- `location` - 工作地点
- `work_year` - 工作经验要求
- `education` - 学历要求
- `job_nature` - 全职/兼职
- `finance_stage` - 融资阶段
- `company_size` - 公司规模
- `industry_field` - 行业领域
- `position_advantage` - 职位亮点
- `skill_labels` - 技能标签
- `position_labels` - 职位标签
- `company_label_list` - 公司标签
- `detail_url` - 详情页链接
- `crawl_time` - 爬取时间

## 使用示例

### 示例1：搜索Python开发职位

```python
from lagou_spider import LagouSpider

spider = LagouSpider()
jobs = spider.crawl(keyword='Python', city='北京', pages=3)
spider.save_data()

print(f"共获取 {len(jobs)} 个职位")
```

### 示例2：搜索多个城市

```python
from lagou_spider import LagouSpider
from data_storage import DataStorage

cities = ['北京', '上海', '深圳', '杭州']
all_jobs = []

for city in cities:
    spider = LagouSpider()
    jobs = spider.crawl(keyword='前端', city=city, pages=2)
    all_jobs.extend(jobs)

    # 每个城市之间等待一下
    import time
    time.sleep(3)

# 统一保存
storage = DataStorage()
storage.save_to_csv(all_jobs, 'multi_city_jobs.csv')
storage.print_statistics(all_jobs)
```

### 示例3：搜索不同技术栈

```python
from lagou_spider import LagouSpider

keywords = ['Python', 'Java', 'Go', 'React']
all_jobs = []

for keyword in keywords:
    spider = LagouSpider()
    jobs = spider.crawl(keyword=keyword, city='北京', pages=2)
    all_jobs.extend(jobs)

# 保存并分析
spider.save_data()
```

## 参数说明

### keyword（关键词）
- 常用：Python、Java、前端、算法、数据分析等
- 可以是职位名称或技术栈

### city（城市）
- 支持的城市：北京、上海、广州、深圳、杭州、成都、南京、武汉、西安、厦门、长沙、苏州、天津、重庆、郑州等
- 必须使用中文城市名

### pages（页数）
- 每页约15个职位
- 建议设置3-10页
- 不要设置太大，避免给服务器造成压力

## 注意事项

### 1. 请求频率

- 已设置默认延迟3秒
- 不要修改得太小，避免被封IP
- 大量爬取时建议增加延迟

### 2. 数据使用

- 仅用于个人学习和求职参考
- 不要用于商业目的
- 尊重网站的使用条款

### 3. 可能遇到的问题

**问题1：返回空数据**
- 检查关键词是否正确
- 检查城市名是否支持
- 查看日志文件 logs/lagou_spider.log

**问题2：请求失败**
- 检查网络连接
- 可能IP被临时限制，等待一段时间再试
- 增加请求延迟时间

**问题3：数据不完整**
- 某些字段可能为空，属正常现象
- 可以通过访问detail_url获取更多信息

## 配置文件

修改 `lagou_config.py` 自定义默认参数：

```python
SEARCH_CONFIG = {
    'keyword': 'Python',  # 默认搜索关键词
    'city': '北京',       # 默认城市
    'page_limit': 10,     # 默认爬取页数
}

REQUEST_CONFIG = {
    'delay': 3,  # 请求间隔（秒）
}
```

## 数据分析

使用内置的数据分析工具：

```python
from data_storage import DataStorage

storage = DataStorage()
data = storage.load_from_csv('lagou_jobs.csv')

# 打印统计信息
storage.print_statistics(data)

# 获取统计数据
stats = storage.get_statistics(data)
print(f"总职位数: {stats['total_jobs']}")
print(f"公司数量: {stats['companies_count']}")
```

## 优势对比

| 特性 | 拉勾网 | Boss直聘 |
|------|--------|----------|
| 是否需要登录 | ❌ 不需要 | ✅ 需要 |
| 反爬虫强度 | 低 | 极高 |
| 数据获取方式 | API直接请求 | 需要Selenium |
| 速度 | 快 | 慢 |
| 适合学习 | ✅ 是 | ❌ 否 |

## 技术实现

- **请求方式**: requests + API
- **数据格式**: JSON
- **存储格式**: CSV + JSON
- **日志记录**: logging模块

## 项目文件

```
boss_job_spider/
├── lagou_spider.py       # 拉勾网爬虫主程序
├── lagou_config.py       # 拉勾网配置文件
├── run_lagou.py          # 快速启动脚本
├── data_storage.py       # 数据存储模块（通用）
└── data/
    ├── lagou_jobs.csv    # CSV格式数据
    └── lagou_jobs.json   # JSON格式数据
```

## 开始使用

现在就试试吧：

```bash
python run_lagou.py
```

祝你爬取顺利！
