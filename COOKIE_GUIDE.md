# Boss直聘爬虫 - Cookie登录方式使用指南

## 为什么需要Cookie？

Boss直聘有严格的反爬虫机制，直接爬取会被拦截。使用Cookie方式可以：
- 绕过登录验证
- 减少被检测的风险
- 获取更完整的数据

## 使用步骤

### 第1步：保存登录Cookie

运行以下命令：

```bash
cd /Users/haihui/test/boss_job_spider
source venv/bin/activate
python save_cookies.py
```

程序会：
1. 打开Boss直聘网站
2. 等待你手动登录
3. 保存你的登录信息

**操作说明：**
- 在打开的浏览器中点击"登录"
- 使用手机号/微信等方式登录
- 登录成功后，回到终端按回车
- Cookie会自动保存到 `data/boss_cookies.json`

### 第2步：运行爬虫

保存Cookie后，运行：

```bash
python run_with_cookies.py
```

或者直接运行主程序：

```bash
python boss_spider_with_cookies.py
```

## 注意事项

### Cookie有效期

- Cookie通常有效期为几天到几周
- 如果爬虫提示登录失败，重新运行第1步保存新Cookie

### 安全提醒

- Cookie文件包含你的登录信息，**不要分享给他人**
- 不要上传到公开的代码仓库
- `.gitignore` 已配置忽略cookie文件

### 如果遇到验证码

程序运行时如果遇到验证码：
1. 程序会暂停并提示
2. 在浏览器窗口中手动完成验证
3. 完成后回到终端按回车继续

## 快速测试

保存Cookie后，快速测试：

```python
from boss_spider_with_cookies import BossSpiderWithCookies
import config

spider = BossSpiderWithCookies()
jobs = spider.crawl(
    keyword='Python',
    city_code=config.CITY_CODES['北京'],
    pages=1,  # 先测试1页
    get_detail=False
)

if jobs:
    print(f"成功获取 {len(jobs)} 个职位！")
    spider.save_data()
else:
    print("未获取到数据，可能需要重新保存Cookie")
```

## 常见问题

**Q: Cookie保存后多久过期？**
A: 通常7-30天，具体取决于Boss直聘的设置。如果失效，重新保存即可。

**Q: 可以在无头模式下运行吗？**
A: 可以。Cookie保存后，在 `config.py` 中设置 `'headless': True` 即可。

**Q: 爬取速度慢怎么办？**
A: 设置 `get_detail=False` 只获取列表信息，速度会快很多。

**Q: 如何判断Cookie是否有效？**
A: 运行爬虫，如果能正常获取数据，Cookie就是有效的。

## 文件说明

- `save_cookies.py` - 保存Cookie工具
- `boss_spider_with_cookies.py` - 使用Cookie的爬虫主程序
- `run_with_cookies.py` - 交互式运行脚本
- `data/boss_cookies.json` - 保存的Cookie文件（自动生成）

## 进阶使用

### 自定义代码

```python
from boss_spider_with_cookies import BossSpiderWithCookies
from data_storage import DataStorage

# 创建爬虫实例
spider = BossSpiderWithCookies()

# 爬取多个城市
cities = ['北京', '上海', '深圳']
all_jobs = []

for city in cities:
    jobs = spider.crawl(
        keyword='前端开发',
        city_code=config.CITY_CODES[city],
        pages=2
    )
    all_jobs.extend(jobs)

# 统一保存和分析
storage = DataStorage()
storage.save_to_csv(all_jobs, 'multi_city_jobs.csv')
storage.print_statistics(all_jobs)
```

## 开始使用

现在运行第1步，保存你的Cookie：

```bash
python save_cookies.py
```
