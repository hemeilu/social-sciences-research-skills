# nature-academic-search

Claude Code 的社会科学文献检索技能包，集成 CrossRef、Semantic Scholar、Web of Science 等数据源。

## 功能

- **多源检索**: 同时查询 CrossRef / Semantic Scholar，自动合并去重
- **引用核验**: 验证 DOI、SSCI/CSSCI 收录状态
- **格式转换**: 导出 .ris / .bib / .enw 引用文件
- **SSCI/CSSCI 索引检查**: 提供核验指引，标注「需核验」

## MCP 工具清单

| 工具 | 功能 |
|------|------|
| `search_crossref` | CrossRef 检索（主要来源） |
| `search_semantic_scholar` | Semantic Scholar 检索（学科过滤） |
| `search_webofscience` | Web of Science 检索（SSCI 核验） |
| `search_scopus` | Scopus 检索（Q1/Q2 核验） |
| `search_google_scholar` | Google Scholar 检索（末选方案） |

## 快速开始

```bash
# 安装依赖
bash install.sh

# 检查 API 连通性
python scripts/preflight.py

# 搜索社会科学文献
# 通过 Claude 提问: "帮我找关于教育不平等的 SSCI 文献"
```

## 配置

在 `config/triggers-academic-search.toml` 中配置触发词。
在 `.env` 中设置 `SEMANTIC_SCHOLAR_API_KEY` 提升 Semantic Scholar 速率。

## 数据来源优先级

1. **英文期刊**: SSCI → A&HCI → Scopus Q1/Q2
2. **中文期刊**: CSSCI 来源 → CSSCI 扩展 → 北大中文核心 → 人大复印
3. **核验规则**: 不可确认收录状态时标注「需核验」，不得断言

详见 [SKILL.md](SKILL.md) 中的完整规则。
