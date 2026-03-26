# 智谱AI网络搜索备用技能 (Zhipu AI Search Backup)

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com/yourusername/zhipu-search-backup)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-purple.svg)](https://claude.ai/claude-code)

一个为 Claude Code 设计的备用网络搜索技能，当内置搜索工具（WebSearch、WebFetch）失效时自动启用。支持多种搜索引擎，智能选择最佳搜索策略。

## 特性

- **多引擎支持** - Google、Bing、百度、360、搜狗
- **跨平台兼容** - Windows、macOS、Linux 全平台支持
- **环境变量配置** - 安全存储 API Key，不泄露敏感信息
- **智能引擎选择** - 根据搜索难度自动选择引擎组合
- **Claude Code 集成** - 无缝集成到 Claude Code 技能系统

## 安装

### 1. 克隆仓库

```bash
git clone https://github.com/yourusername/zhipu-search-backup.git ~/.claude/skills/zhipu-search-backup
```

### 2. 获取 API Key

访问 [智谱AI开放平台](https://open.bigmodel.cn/) 注册账号并获取 API Key。

### 3. 配置环境变量

**Windows (PowerShell)**
```powershell
[System.Environment]::SetEnvironmentVariable('ZHIPU_API_KEY', 'your_api_key_here', 'User')
```

**macOS/Linux (Bash/Zsh)**
```bash
echo 'export ZHIPU_API_KEY="your_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```

详细配置说明请查看 [skill.md](skill.md)。

### 4. 验证安装

在 Claude Code 中输入 `/zhipu-search-backup` 或直接描述搜索需求即可使用。

## 使用方法

### 在 Claude Code 中使用

```
/zhipu-search-backup

> "搜索最新的 AI 安全研究进展"
```

技能会自动：
1. 分析搜索需求
2. 选择合适的搜索引擎
3. 执行搜索并整合结果
4. 返回结构化的搜索结果

### 命令行使用

```bash
# 使用 Python 脚本
python scripts/search.py "搜索内容" -e google -n 10
```

## 搜索引擎策略

| 引擎 | 适用场景 |
|------|---------|
| Google | 通用搜索、国际内容、技术问题 |
| Bing | 备用通用搜索、英文内容 |
| 百度 | 中文内容、国内资讯 |
| 360 | 国内内容补充 |
| 搜狗 | 微信文章、社交内容 |

### 搜索难度分级

- **简单** → 单一引擎
- **中等** → 2 个引擎互补
- **复杂** → 3+ 个引擎全面覆盖

## 项目结构

```
zhipu-search-backup/
├── skill.md              # 技能主文件
├── README.md             # 项目说明
├── LICENSE               # MIT 许可证
├── .env.example          # 环境变量示例
└── scripts/
    └── search.py         # 命令行搜索脚本
```

## 故障排除

### 环境变量未生效

- Windows: 重启终端或 IDE
- macOS/Linux: 运行 `source ~/.bashrc` 或 `source ~/.zshrc`

### API 返回 401

- 检查 API Key 是否正确
- 确认 API Key 未过期

### cURL 在 Windows 报错

- 使用 PowerShell 版本的命令
- 或安装 Git Bash 使用 Linux 风格命令

## 注意事项

1. 此技能仅作为备用方案，优先使用 Claude 内置搜索
2. API Key 通过环境变量配置，不要硬编码在代码中
3. 注意请求频率限制
4. 搜索结果需验证时效性和准确性

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

## 相关链接

- [智谱AI开放平台](https://open.bigmodel.cn/)
- [Claude Code](https://claude.ai/claude-code)

## 免责声明

本技能仅供学习和研究使用。使用本技能产生的任何后果由使用者自行承担。请遵守智谱AI的服务条款和相关法律法规。
