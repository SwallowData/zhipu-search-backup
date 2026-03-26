---
name: zhipu-search-backup
description: 智谱AI网络搜索备用技能。当主流搜索工具（WebSearch、WebFetch）失效时启用。支持多种搜索引擎，根据搜索难度灵活选择。跨平台兼容（Windows/macOS/Linux）。
---

# 智谱AI网络搜索备用技能

这是一个**备用搜索技能**，仅在 Claude 内置搜索工具失效时使用。

## 特性

- 多引擎支持：Google、Bing、百度、360、搜狗
- 跨平台兼容：Windows、macOS、Linux
- 环境变量配置：安全存储 API Key
- 智能引擎选择：根据搜索难度自动选择

## 触发条件

仅在以下情况下启用此技能：
- WebSearch 工具返回错误（如限流、超时、不可用）
- WebFetch/mcp__web_reader 工具无法获取内容
- 需要中文搜索结果或国内内容时

## 安装配置

### 1. 设置环境变量

**Windows (PowerShell)**
```powershell
# 临时设置（当前会话）
$env:ZHIPU_API_KEY = "your_api_key_here"

# 永久设置
[System.Environment]::SetEnvironmentVariable('ZHIPU_API_KEY', 'your_api_key_here', 'User')
```

**Windows (CMD)**
```cmd
# 临时设置
set ZHIPU_API_KEY=your_api_key_here

# 永久设置（需要管理员权限）
setx ZHIPU_API_KEY "your_api_key_here"
```

**macOS/Linux (Bash/Zsh)**
```bash
# 临时设置
export ZHIPU_API_KEY="your_api_key_here"

# 永久设置（添加到 ~/.bashrc 或 ~/.zshrc）
echo 'export ZHIPU_API_KEY="your_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```

**macOS/Linux (Fish)**
```bash
# 临时设置
set -x ZHIPU_API_KEY "your_api_key_here"

# 永久设置（添加到 ~/.config/fish/config.fish）
echo 'set -x ZHIPU_API_KEY "your_api_key_here"' >> ~/.config/fish/config.fish
```

### 2. 验证配置

```bash
# Windows
echo %ZHIPU_API_KEY%

# macOS/Linux
echo $ZHIPU_API_KEY
```

## API 配置

```
Endpoint: https://open.bigmodel.cn/api/paas/v4/tools/webSearch
API Key: 通过环境变量 ZHIPU_API_KEY 配置
```

**获取 API Key**：访问 [智谱AI开放平台](https://open.bigmodel.cn/) 注册并获取

## 搜索引擎选择策略

根据搜索难度和需求，灵活选择搜索引擎：

| 引擎编号 | 名称 | 适用场景 |
|---------|------|---------|
| `google` | Google | 通用搜索、国际内容、技术问题 |
| `bing` | Bing | 备用通用搜索、英文内容 |
| `baidu` | 百度 | 中文内容、国内资讯 |
| `360` | 360搜索 | 国内内容补充 |
| `sogou` | 搜狗 | 微信文章、社交内容 |

### 搜索难度分级

**简单搜索**（使用单一引擎）：
- 直接事实查询（如"Python版本号"）
- 官方文档查找
- 名词解释

**中等搜索**（使用 2 个引擎）：
- 技术问题排查
- 最新资讯获取
- 对比类查询

**复杂搜索**（使用 3+ 个引擎）：
- 深度调研
- 争议性话题
- 需要多角度信息

## API 调用示例

### Python 调用（跨平台）

```python
import os
import requests
import json

# 从环境变量获取 API Key
API_KEY = os.environ.get("ZHIPU_API_KEY")
if not API_KEY:
    raise ValueError("请设置环境变量 ZHIPU_API_KEY")

url = "https://open.bigmodel.cn/api/paas/v4/tools/webSearch"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "query": "搜索关键词",
    "search_engine": "google",  # 或 baidu, bing 等
    "top_k": 10  # 返回结果数量
}

response = requests.post(url, headers=headers, json=payload)
results = response.json()
```

### cURL 调用（跨平台）

**Windows (CMD)**
```cmd
curl -X POST "https://open.bigmodel.cn/api/paas/v4/tools/webSearch" -H "Authorization: Bearer %ZHIPU_API_KEY%" -H "Content-Type: application/json" -d "{\"query\": \"搜索内容\", \"search_engine\": \"google\", \"top_k\": 10}"
```

**Windows (PowerShell)**
```powershell
$headers = @{
    "Authorization" = "Bearer $env:ZHIPU_API_KEY"
    "Content-Type" = "application/json"
}
$body = @{
    query = "搜索内容"
    search_engine = "google"
    top_k = 10
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://open.bigmodel.cn/api/paas/v4/tools/webSearch" -Method Post -Headers $headers -Body $body
```

**macOS/Linux**
```bash
curl -X POST "https://open.bigmodel.cn/api/paas/v4/tools/webSearch" \
  -H "Authorization: Bearer $ZHIPU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "搜索内容",
    "search_engine": "google",
    "top_k": 10
  }'
```

## 使用指南

当此技能被激活时：

1. **分析搜索需求**
   - 判断搜索难度（简单/中等/复杂）
   - 确定是否需要中文/英文结果
   - 识别是否需要特定类型内容（学术、新闻、社交等）

2. **选择搜索引擎**
   - 简单查询 → 单一引擎
   - 中等查询 → 2 个引擎互补（如 google + baidu）
   - 复杂查询 → 3+ 个引擎全面覆盖

3. **执行搜索**
   - 使用环境变量中的 API Key 调用 API
   - 整合多引擎结果（去重、排序）
   - 提取关键信息

4. **返回结果**
   - 以结构化方式呈现
   - 标注信息来源和搜索引擎
   - 如结果不足，可尝试其他引擎

## 响应格式

```json
{
  "code": 200,
  "msg": "success",
  "items": [
    {
      "title": "结果标题",
      "url": "https://example.com",
      "content": "内容摘要...",
      "media": "来源媒体",
      "time": "发布时间"
    }
  ]
}
```

## 跨平台脚本

### 便捷搜索脚本（Python）

创建 `search.py`：

```python
#!/usr/bin/env python3
import os
import sys
import requests
import json
import argparse

def search(query, engine="google", top_k=10):
    api_key = os.environ.get("ZHIPU_API_KEY")
    if not api_key:
        print("错误: 请设置环境变量 ZHIPU_API_KEY", file=sys.stderr)
        sys.exit(1)

    url = "https://open.bigmodel.cn/api/paas/v4/tools/webSearch"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "query": query,
        "search_engine": engine,
        "top_k": top_k
    }

    response = requests.post(url, headers=headers, json=payload)
    return response.json()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="智谱AI网络搜索")
    parser.add_argument("query", help="搜索关键词")
    parser.add_argument("-e", "--engine", default="google", help="搜索引擎")
    parser.add_argument("-n", "--num", type=int, default=10, help="结果数量")
    args = parser.parse_args()

    results = search(args.query, args.engine, args.num)
    print(json.dumps(results, ensure_ascii=False, indent=2))
```

**使用方法**：
```bash
# 设置环境变量后
python search.py "搜索内容" -e google -n 10
```

## 故障排除

### 问题：环境变量未生效

**Windows**：
- 重新启动终端或 IDE
- 检查系统环境变量设置

**macOS/Linux**：
- 运行 `source ~/.bashrc` 或 `source ~/.zshrc`
- 检查 shell 类型：`echo $SHELL`

### 问题：API 返回 401

- 检查 API Key 是否正确
- 确认 API Key 未过期

### 问题：cURL 在 Windows 报错

- 使用 PowerShell 版本的命令
- 或安装 Git Bash 使用 Linux 风格命令

## 注意事项

1. 此技能仅作为备用方案，优先使用 Claude 内置搜索
2. API Key 通过环境变量配置，不要硬编码在代码中
3. 注意请求频率限制
4. 搜索结果需验证时效性和准确性
5. 生产环境建议使用更安全的密钥管理方案（如 AWS Secrets Manager、Azure Key Vault）

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request
