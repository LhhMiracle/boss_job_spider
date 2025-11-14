# VS Code 测试文件

## 如果你能在VS Code中看到这个文件

那说明一切正常！你现在可以：

1. ✓ 在左侧文件树中看到我创建的所有文件
2. ✓ 点击文件查看内容
3. ✓ 在编辑器中修改代码
4. ✓ 在终端中和我对话

## 推荐的VS Code扩展

安装这些扩展可以提升体验：

- **Python** - 微软官方Python扩展
- **Pylance** - Python语言服务器
- **Jupyter** - 如果要做数据分析

## 当前项目结构

```
boss_job_spider/
├── 核心爬虫
│   ├── boss_spider.py              # Boss直聘爬虫（有反爬虫限制）
│   ├── boss_spider_with_cookies.py # Cookie版本
│   ├── lagou_spider.py             # 拉勾网爬虫（也有限制）
│
├── 配置文件
│   ├── config.py                   # Boss配置
│   ├── lagou_config.py             # 拉勾配置
│
├── 工具脚本
│   ├── save_cookies.py             # Cookie保存工具
│   ├── run_lagou.py                # 拉勾快速启动
│   ├── data_storage.py             # 数据存储模块
│
├── 文档
│   ├── README.md                   # 总文档
│   ├── COOKIE_GUIDE.md             # Cookie使用指南
│   ├── LAGOU_README.md             # 拉勾使用指南
│
└── 数据目录
    ├── data/                       # CSV、JSON数据
    └── logs/                       # 日志文件
```

## 下一步

现在你可以：
1. 浏览项目文件
2. 查看我写的代码
3. 在终端中继续和我对话
4. 决定下一步做什么

删除这个测试文件：只需在VS Code中右键点击 `VSCODE_TEST.md` → Delete
