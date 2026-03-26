#!/usr/bin/env python3
"""
智谱AI网络搜索脚本
跨平台命令行搜索工具

支持 Windows、macOS、Linux
"""

import os
import sys
import json
import argparse
import urllib.request
import urllib.error
from typing import Dict, Any, List, Optional


class ZhipuSearcher:
    """智谱AI搜索客户端"""

    def __init__(self, api_key: Optional[str] = None):
        """
        初始化搜索客户端

        Args:
            api_key: 智谱AI API Key，如果不提供则从环境变量读取
        """
        self.api_key = api_key or os.environ.get("ZHIPU_API_KEY")
        if not self.api_key:
            raise ValueError(
                "未找到 API Key。请设置环境变量 ZHIPU_API_KEY "
                "或通过 --api-key 参数提供。"
            )

        self.endpoint = os.environ.get(
            "ZHIPU_API_ENDPOINT",
            "https://open.bigmodel.cn/api/paas/v4/tools/webSearch"
        )

    def search(
        self,
        query: str,
        engine: str = "google",
        top_k: int = 10
    ) -> Dict[str, Any]:
        """
        执行搜索

        Args:
            query: 搜索关键词
            engine: 搜索引擎 (google, bing, baidu, 360, sogou)
            top_k: 返回结果数量

        Returns:
            搜索结果字典
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "query": query,
            "search_engine": engine,
            "top_k": top_k
        }

        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                self.endpoint,
                data=data,
                headers=headers,
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=30) as response:
                result = json.loads(response.read().decode("utf-8"))
                return result

        except urllib.error.HTTPError as e:
            error_data = json.loads(e.read().decode("utf-8"))
            return {
                "error": True,
                "code": e.code,
                "message": error_data.get("error", {}).get("message", str(e))
            }
        except urllib.error.URLError as e:
            return {
                "error": True,
                "message": f"网络错误: {e.reason}"
            }
        except Exception as e:
            return {
                "error": True,
                "message": f"未知错误: {str(e)}"
            }

    def format_results(self, results: Dict[str, Any]) -> str:
        """
        格式化搜索结果为易读文本

        Args:
            results: 搜索结果字典

        Returns:
            格式化的文本
        """
        if results.get("error"):
            return f"搜索失败: {results.get('message', '未知错误')}"

        items = results.get("items", [])
        if not items:
            return "未找到相关结果"

        output = []
        output.append(f"找到 {len(items)} 条结果:\n")

        for i, item in enumerate(items, 1):
            title = item.get("title", "无标题")
            url = item.get("url", "")
            content = item.get("content", "")
            media = item.get("media", "")
            time_str = item.get("time", "")

            output.append(f"{i}. {title}")
            if url:
                output.append(f"   链接: {url}")
            if media:
                output.append(f"   来源: {media}")
            if time_str:
                output.append(f"   时间: {time_str}")
            if content:
                # 截断过长的内容
                content_preview = content[:150] + "..." if len(content) > 150 else content
                output.append(f"   摘要: {content_preview}")
            output.append("")

        return "\n".join(output)


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="智谱AI网络搜索 - 跨平台命令行工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s "Python异步编程"
  %(prog)s "AI安全研究" -e baidu -n 5
  %(prog)s "最新科技新闻" -e google --json

支持的搜索引擎:
  google  - Google搜索（默认）
  bing    - Bing搜索
  baidu   - 百度搜索
  360     - 360搜索
  sogou   - 搜狗搜索
        """
    )

    parser.add_argument(
        "query",
        help="搜索关键词"
    )
    parser.add_argument(
        "-e", "--engine",
        default="google",
        choices=["google", "bing", "baidu", "360", "sogou"],
        help="搜索引擎 (默认: google)"
    )
    parser.add_argument(
        "-n", "--num",
        type=int,
        default=10,
        help="返回结果数量 (默认: 10)"
    )
    parser.add_argument(
        "-k", "--api-key",
        help="API Key (如果不提供则从环境变量 ZHIPU_API_KEY 读取)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="以JSON格式输出结果"
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="输出原始API响应"
    )

    args = parser.parse_args()

    try:
        searcher = ZhipuSearcher(api_key=args.api_key)
        results = searcher.search(args.query, args.engine, args.num)

        if args.json or args.raw:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            print(searcher.format_results(results))

        # 根据结果返回适当的退出码
        if results.get("error"):
            sys.exit(1)
        else:
            sys.exit(0)

    except ValueError as e:
        print(f"配置错误: {e}", file=sys.stderr)
        sys.exit(2)
    except KeyboardInterrupt:
        print("\n搜索已取消", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
