# 自动化任务处理机器人 (Auto Task Processing Bot)

## 项目介绍
这是一个智能化的自动化任务处理机器人，能够从网络收集各种资源数据，支持多种免费API和TOKEN的集成，完全使用免费资源运行。

## 主要功能
- 📊 网络数据收集与爬取
- 🤖 自动化任务调度与执行
- 🔌 多种免费API集成（OpenAI Free、GitHub API、News API等）
- 💾 数据持久化存储
- 📧 结果通知与日志记录
- 🔄 定时任务管理
- 🛡️ 错误重试机制

## 技术栈
- **语言**: Python 3.9+
- **框架**: FastAPI / APScheduler
- **数据库**: SQLite / MongoDB
- **爬虫**: BeautifulSoup4 / Scrapy
- **异步**: asyncio / aiohttp
- **API**: requests / httpx

## 项目结构
```
Jun/
├── auto_task_bot/
│   ├── __init__.py
│   ├── main.py                 # 主程序入口
│   ├── config.py               # 配置管理
│   ├── requirements.txt         # 依赖列表
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py       # 基础智能体类
│   │   ├── crawler_agent.py    # 网络爬虫智能体
│   │   ├── api_agent.py        # API调用智能体
│   │   └── task_agent.py       # 任务管理智能体
│   ├── tasks/
│   │   ├── __init__.py
│   │   ├── scheduled_tasks.py  # 定时任务定义
│   │   └── task_handlers.py    # 任务处理器
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── http_client.py      # HTTP客户端
│   │   ├── parser.py           # 数据解析器
│   │   ├── logger.py           # 日志记录
│   │   └── free_apis.py        # 免费API管理
│   ├── models/
│   │   ├── __init__.py
│   │   └── data_models.py      # 数据模型定义
│   └── storage/
│       ├── __init__.py
│       └── database.py         # 数据存储
├── tests/
│   ├── __init__.py
│   ├── test_agents.py
│   └── test_tasks.py
├── docs/
│   ├── API_GUIDE.md            # API使用指南
│   └── SETUP_GUIDE.md          # 设置指南
└── .env.example                # 环境变量示例
```

## 快速开始

### 1. 环境配置
```bash
# 克隆项目
git clone https://github.com/JunChan567/Jun.git
cd Jun

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r auto_task_bot/requirements.txt
```

### 2. 配置免费TOKEN
在 `.env` 文件中配置：
```
# 免费API Keys
GITHUB_TOKEN=your_github_token
NEWS_API_KEY=your_news_api_key
OPENWEATHER_API_KEY=your_openweather_key

# 数据库配置
DATABASE_URL=sqlite:///./bot.db

# 日志配置
LOG_LEVEL=INFO
```

### 3. 运行机器人
```bash
cd auto_task_bot
python main.py
```

## 免费API资源

| API | 描述 | 免费额度 | 官网 |
|-----|------|--------|------|
| GitHub API | 代码仓库数据 | 60请求/小时 | https://api.github.com |
| News API | 新闻数据 | 100请求/天 | https://newsapi.org |
| OpenWeather | 天气数据 | 1000请求/天 | https://openweathermap.org |
| JSONPlaceholder | 假数据API | 无限制 | https://jsonplaceholder.typicode.com |
| REST Countries | 国家数据 | 无限制 | https://restcountries.com |
| CoinGecko | 加密货币数据 | 无限制 | https://coingecko.com |

## 主要特性

### 1. 智能体系统
- 基础智能体类用于扩展
- 爬虫智能体用于网络数据收集
- API智能体用于调用第三方API
- 任务智能体用于任务管理

### 2. 定时任务
```python
# 示例：每天早上8点收集新闻
@scheduler.scheduled_job('cron', hour=8, minute=0)
async def collect_daily_news():
    pass
```

### 3. 数据存储
- SQLite本地存储
- 支持扩展到MongoDB等
- 自动备份机制

### 4. 错误处理
- 自动重试机制
- 详细的日志记录
- 异常通知

## 开发指南

### 创建自定义智能体
```python
from agents.base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    async def execute(self, task):
        # 你的逻辑
        pass
```

### 添加新的定时任务
编辑 `tasks/scheduled_tasks.py` 并使用APScheduler装饰器

### 集成新的API
在 `utils/free_apis.py` 中添加新的API客户端类

## 贡献指南
欢迎提交PR和Issue！

## 许可证
MIT License
