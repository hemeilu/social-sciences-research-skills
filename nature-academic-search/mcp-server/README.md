# Social Science Academic Search MCP Server

社会科学文献检索 MCP 服务器，以 CrossRef 为主要数据源，Semantic Scholar 为辅助。

## 工具

| 工具 | 功能 |
|------|------|
| `search_papers` | 统一搜索，支持 CrossRef 和 Semantic Scholar |
| `get_paper_by_id` | 按 DOI 获取详情 |
| `get_citation` | 格式化引用 (APA / Chicago / IEEE 等) |

## 配置

环境变量:
- `SEMANTIC_SCHOLAR_API_KEY` - 可选，提升 Semantic Scholar 速率限制

配置文件: `config.toml`

## 使用

Claude Code 会自动加载此服务器。工具通过 `academic-search` skill 调用。

## 注意

本服务器专用于社会科学文献检索。
