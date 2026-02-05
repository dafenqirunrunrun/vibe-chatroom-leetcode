# 🚀 Real-Time Chatroom with Interview Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![Vue.js](https://img.shields.io/badge/Vue.js-3.0+-brightgreen.svg)
![WebSocket](https://img.shields.io/badge/WebSocket-Real--time-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

[![Live Demo](https://img.shields.io/badge/Demo-Live-brightgreen.svg)](http://localhost:8000)
[![GitHub stars](https://img.shields.io/github/stars/dafenqirunrunrun/vibe-chatroom-leetcode.svg?style=social&label=Star)](https://github.com/dafenqirunrunrun/vibe-chatroom-leetcode)

**一个功能丰富的实时聊天室应用，集成了 AI 面试助手功能**

</div>

## ✨ 特性

### 🎯 核心功能
- **实时聊天**: 基于 WebSocket 的低延迟通信
- **用户管理**: 在线用户计数，加入/离开通知
- **消息历史**: 新用户自动获取聊天记录
- **响应式设计**: 完美适配桌面端和移动端

### 🤖 面试助手
- **每日一题**: LeetCode 每日挑战自动推送
- **智能触发**: 输入 `/daily` 获取今日题目
- **精美显示**: 渐变色题目卡片，结构化内容展示
- **解题提示**: 包含完整题目描述和代码示例

### 🎨 视觉体验
- **赛博朋克风**: 动态发光边框，渐变光晕效果
- **深色主题**: WhatsApp 风格的现代 UI 设计
- **流畅动画**: 消息滑入效果，平滑滚动体验
- **自适应布局**: 桌面端 1200px 宽敞空间，移动端完美适配

## 🛠️ 技术栈

### 后端技术
| 技术 | 版本 | 用途 |
|------|------|------|
| **Python** | 3.11+ | 主要编程语言 |
| **FastAPI** | 0.104+ | Web 框架，API 服务 |
| **WebSocket** | - | 实时双向通信 |
| **Jinja2** | - | 模板引擎 |
| **Uvicorn** | - | ASGI 服务器 |
| **Asyncio** | - | 异步编程支持 |

### 前端技术
| 技术 | 版本 | 用途 |
|------|------|------|
| **Vue.js** | 3.0+ | 前端框架，响应式 UI |
| **WebSocket API** | - | 实时通信客户端 |
| **CSS3** | - | 现代样式设计 |
| **HTML5** | - | 语义化结构 |

### 开发工具
- **包管理**: pip / requirements.txt
- **代码格式化**: black (可选)
- **测试**: pytest (可选)

## 🚀 快速开始

### 环境要求
- Python 3.11 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/dafenqirunrunrun/vibe-chatroom-leetcode.git
cd chatroom
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **启动服务**
```bash
python main.py
```

4. **访问应用**
打开浏览器访问: http://localhost:8000

## 📖 使用指南

### 基本聊天
1. 输入昵称进入聊天室
2. 在消息框中输入内容并发送
3. 实时查看其他用户的消息

### 面试助手
1. 在聊天框中输入 `/daily`
2. 系统自动推送今日 LeetCode 每日一题
3. 查看题目描述、难度和解题提示

### 快捷键
- `Enter`: 发送消息
- `Shift + Enter`: 换行（消息输入框）

## 📁 项目结构

```
chatroom/
├── main.py                    # FastAPI 主应用，WebSocket 处理
├── requirements.txt           # Python 依赖包列表
├── templates/
│   └── index.html            # Vue.js 前端应用
├── test_interview_assistant.py # 面试助手功能测试
├── interview_assistant_guide.md # 面试助手使用指南
├── layout_optimization_report.md # 布局优化报告
└── README.md                 # 项目说明文档
```

## 🔧 核心实现

### WebSocket 连接管理
```python
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.messages: List[Dict] = []
        self.user_names: Dict[WebSocket, str] = {}
```

### 面试助手功能
```python
async def get_daily_problem(self):
    """获取 LeetCode 每日一题"""
    # 返回结构化题目数据
```

### 前端响应式设计
```css
.app-container {
    max-width: 1200px;
    height: 95vh;
    /* 赛博朋克发光效果 */
}
```

## 🎨 界面预览

### 聊天界面
- 深色主题设计
- 实时消息显示
- 在线用户计数
- 响应式布局

### 面试助手
- 渐变色题目卡片
- 结构化内容展示
- 代码高亮显示
- 自适应滚动

## 🌟 特色功能详解

### 实时通信
- 基于 WebSocket 的双向通信
- 毫秒级消息延迟
- 自动重连机制
- 连接状态管理

### 面试助手
- 每日 LeetCode 题目推送
- 智能指令识别 (`/daily`)
- 精美题目卡片显示
- 完整解题提示

### 视觉设计
- 赛博朋克风格发光边框
- 动态光晕呼吸效果
- 平滑滚动动画
- 移动端完美适配

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发流程
1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

### 代码规范
- 使用 Python 类型提示
- 遵循 PEP 8 代码风格
- 添加适当的注释
- 编写测试用例

## 📝 更新日志

### v1.0.0 (2026-02-05)
- ✨ 实时聊天功能
- 🤖 面试助手集成
- 🎨 赛博朋克 UI 设计
- 📱 响应式布局优化
- 🔧 WebSocket 连接管理

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的 Python Web 框架
- [Vue.js](https://vuejs.org/) - 渐进式 JavaScript 框架
- [LeetCode](https://leetcode.com/) - 算法题目来源
- [WebSocket](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket) - 实时通信技术

## 📞 联系方式

- **GitHub**: [@dafenqirunrunrun](https://github.com/dafenqirunrunrun)
- **邮箱**: 1900992006@qq.com

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给个 Star！**

Made with ❤️ by [dafenqirunrunrun](https://github.com/dafenqirunrunrun)

</div>