# Data Agent

基于 LangGraph 构建的智能数据查询代理，能够将自然语言查询转换为 SQL 语句并执行，实现智能化的数据查询与分析。

## 功能特性

- **自然语言转 SQL**：支持将中文自然语言查询自动转换为 SQL 语句
- **多数据源支持**：集成 MySQL、Qdrant 向量数据库、Elasticsearch
- **智能检索**：基于向量检索和全文检索，精准匹配表、字段和指标
- **SQL 验证与纠错**：自动验证生成的 SQL 正确性，并支持错误纠正
- **异步处理**：采用异步架构，支持高并发查询

## 技术栈

| 组件 | 技术 | 用途 |
|------|------|------|
| 工作流引擎 | LangGraph | 编排多节点工作流 |
| 大语言模型 | Qwen (阿里云通义千问) | SQL 生成与验证 |
| 向量数据库 | Qdrant | 字段和指标的向量检索 |
| 全文检索 | Elasticsearch | 维度值的全文匹配 |
| 关系数据库 | MySQL | 元数据存储和数据查询 |
| 向量化 | BAAI/bge-large-zh-v1.5 | 文本向量化 |

## 项目结构

```
data-agent/
├── app/
│   ├── agent/           # 智能代理核心模块
│   │   ├── graph.py     # LangGraph 工作流定义
│   │   ├── state.py     # 状态管理
│   │   ├── context.py   # 上下文管理
│   │   ├── llm.py       # LLM 客户端
│   │   └── nodes/       # 工作流节点
│   │       ├── extract_keywords.py    # 关键词提取
│   │       ├── recall_column.py       # 字段召回
│   │       ├── recall_value.py        # 值召回
│   │       ├── recall_metric.py       # 指标召回
│   │       ├── filter_table.py        # 表过滤
│   │       ├── filter_metric.py       # 指标过滤
│   │       ├── generate_sql.py        # SQL 生成
│   │       ├── validate_sql.py        # SQL 验证
│   │       ├── correct_sql.py         # SQL 纠错
│   │       └── run_sql.py             # SQL 执行
│   ├── clients/         # 客户端管理器
│   ├── repositories/    # 数据访问层
│   ├── services/        # 业务服务
│   ├── models/          # 数据库模型
│   ├── entities/        # 业务实体
│   ├── conf/            # 配置管理
│   └── scripts/         # 脚本工具
├── conf/
│   └── app_config.yaml  # 应用配置
└── main.py              # 入口文件
```

## 工作流程

```
START → extract_keywords → recall_column → merge_retrieved_info → filter_table → add_extra_context → generate_sql → validate_sql → run_sql → END
                          → recall_value →
                          → recall_metric →               filter_metric →
                                                        ↓
                                        validate_sql → correct_sql → run_sql
```

## 核心流程说明

1. **关键词提取**：从用户查询中提取关键业务术语
2. **多维度召回**：同时召回相关的字段、值和指标信息
3. **信息合并**：整合所有召回的元数据信息
4. **智能过滤**：根据上下文过滤出相关的表和指标
5. **上下文增强**：添加额外的业务规则和约束
6. **SQL 生成**：调用 LLM 生成 SQL 语句
7. **SQL 验证**：检查 SQL 语法和逻辑正确性
8. **SQL 纠错**：如验证失败，自动纠正 SQL
9. **SQL 执行**：在数据仓库中执行 SQL 并返回结果

## 快速开始

### 环境要求

- Python 3.12+
- MySQL 8.0+
- Qdrant 1.10+
- Elasticsearch 8.0+

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行示例

```bash
python -m app.agent.graph
```

## 元知识构建

运行脚本构建元数据索引：

```bash
python -m app.scripts.build_meta_knowledge
```

## 许可证

MIT License

        