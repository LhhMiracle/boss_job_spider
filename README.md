# Boss直聘招聘信息爬虫

一个用于爬取Boss直聘招聘信息的Python爬虫项目，支持自定义搜索、多城市爬取、数据分析等功能。

## 功能特点

- 自动化爬取Boss直聘职位信息
- 支持自定义关键词、城市、页数
- 可选择是否获取职位详情页
- 数据保存为CSV和JSON格式
- 内置数据统计分析功能
- 完善的日志记录
- 反爬虫处理

## 数据字段

爬取的数据包含以下字段：

- `job_name` - 职位名称
- `salary` - 薪资范围
- `company_name` - 公司名称
- `location` - 工作地点
- `experience` - 经验要求
- `education` - 学历要求
- `company_type` - 公司行业
- `company_scale` - 公司规模
- `company_status` - 公司状态（融资情况等）
- `hr_name` - HR信息
- `job_highlights` - 职位亮点（可选）
- `job_description` - 职位描述（可选）
- `company_description` - 公司描述（可选）
- `detail_url` - 详情页链接
- `crawl_time` - 爬取时间

## 安装依赖

### 1. 安装Python包

```bash
pip install -r requirements.txt
```

### 2. 安装Chrome浏览器

确保系统已安装Chrome浏览器。程序会自动下载对应的ChromeDriver。

## 配置

在 `config.py` 中修改配置：

```python
# 搜索配置
SEARCH_CONFIG = {
    'keyword': 'Python开发',  # 搜索关键词
    'city': '101010100',  # 城市代码
    'page_limit': 10,  # 爬取页数
}

# 城市代码
CITY_CODES = {
    '北京': '101010100',
    '上海': '101020100',
    '广州': '101280100',
    '深圳': '101280600',
    # ...
}
```

## 使用方法

### 方法1: 直接运行示例

```bash
python example.py
```

然后根据提示选择要运行的示例。

### 方法2: 基本使用

```python
from boss_spider import BossSpider

# 创建爬虫实例
spider = BossSpider()

# 开始爬取（使用默认配置）
spider.crawl()

# 保存数据
spider.save_data(format='all')  # 保存为CSV和JSON
```

### 方法3: 自定义搜索

```python
from boss_spider import BossSpider
import config

spider = BossSpider()

# 自定义搜索参数
spider.crawl(
    keyword='Java开发',           # 搜索关键词
    city_code=config.CITY_CODES['深圳'],  # 城市
    pages=5,                      # 爬取页数
    get_detail=True              # 是否获取详情页
)

spider.save_data(format='csv')   # 只保存为CSV
```

### 方法4: 多城市爬取

```python
from boss_spider import BossSpider
from data_storage import DataStorage
import config

cities = ['北京', '上海', '深圳']
all_jobs = []

for city in cities:
    spider = BossSpider()
    jobs = spider.crawl(
        keyword='前端开发',
        city_code=config.CITY_CODES[city],
        pages=3,
        get_detail=False
    )
    all_jobs.extend(jobs)

# 保存所有数据
storage = DataStorage()
storage.save_to_csv(all_jobs, 'multi_city_jobs.csv')
storage.print_statistics(all_jobs)
```

### 方法5: 数据分析

```python
from data_storage import DataStorage

storage = DataStorage()

# 加载数据
data = storage.load_from_csv()

# 打印统计信息
storage.print_statistics(data)

# 获取统计数据
stats = storage.get_statistics(data)
print(stats)
```

## 项目结构

```
boss_job_spider/
├── boss_spider.py      # 主爬虫程序
├── config.py           # 配置文件
├── data_storage.py     # 数据存储模块
├── example.py          # 使用示例
├── requirements.txt    # 依赖包
├── README.md          # 说明文档
├── data/              # 数据存储目录
│   ├── boss_jobs.csv
│   └── boss_jobs.json
└── logs/              # 日志目录
    └── spider.log
```

## 重要参数说明

### get_detail 参数

- `True`: 获取职位详情页（包含职位描述、公司介绍等），速度较慢
- `False`: 只获取列表页信息，速度快，适合快速预览

### pages 参数

建议不要设置太大的值（建议 < 10），避免：
- 触发反爬虫机制
- 消耗过多时间
- 给服务器造成压力

## 注意事项

### 1. 反爬虫

Boss直聘有反爬虫机制，本项目已做基本处理：
- 使用Selenium模拟真实浏览器
- 添加请求延迟
- 随机User-Agent
- 隐藏webdriver特征

### 2. 使用规范

- 控制爬取频率，避免频繁请求
- 遵守网站的robots.txt协议
- 仅用于学习和个人使用
- 不要用于商业目的
- 尊重数据隐私

### 3. 可能遇到的问题

**问题1: 需要登录**
- Boss直聘可能要求登录才能查看完整信息
- 可以在浏览器打开后手动登录，程序会保持会话

**问题2: 验证码**
- 如果触发验证码，程序会暂停
- 手动完成验证后，程序会继续

**问题3: 没有数据**
- 检查网络连接
- 确认搜索关键词和城市代码正确
- 查看logs/spider.log日志文件

## 数据用途建议

爬取的数据可以用于：

1. **职业规划** - 了解目标职位的薪资水平、要求等
2. **市场调研** - 分析行业趋势、热门技术栈
3. **求职准备** - 收集心仪公司的招聘信息
4. **数据分析** - 练习数据分析和可视化技能
5. **学习研究** - 作为爬虫学习的实践项目

## 进阶功能建议

可以继续开发的功能：

1. 数据可视化（薪资分布、热门技能等）
2. 定时爬取，监控职位变化
3. 邮件通知（有新职位时发送邮件）
4. 数据库存储（MySQL、MongoDB等）
5. Web界面（使用Flask/Django展示数据）

## 许可证

本项目仅供学习交流使用。

## 免责声明

本项目仅用于技术学习和研究，使用者需遵守相关法律法规和网站使用条款。作者不对使用本项目造成的任何问题负责。
