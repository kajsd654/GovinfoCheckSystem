# GovinfoCheckSystemV1

政府信息检查系统第一版

## 项目简介

这是一个用于检查政府信息的系统，提供信息验证、查询和管理功能。

## 目录结构

```
GovinfoCheckSystemV1/
├── app/               # 主应用代码
├── migrations/        # 数据库迁移文件
├── tests/             # 测试代码
├── static/            # 静态资源（CSS、JS、图片等）
├── templates/         # 模板文件
├── docs/              # 文档
├── requirements/      # 依赖配置文件
├── tools/             # 工具脚本
├── .env/              # 环境变量配置
└── README.md          # 项目说明文档
```

## 功能特性

- 政府信息验证
- 信息查询功能
- 权限管理
- 日志记录
- 数据统计分析

## 技术栈

- 后端：Python + Flask/Django
- 数据库：MySQL/PostgreSQL
- 前端：HTML + CSS + JavaScript

## 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装依赖

```bash
pip install -r requirements/base.txt
```

### 配置环境变量

在`.env`目录下创建相应的环境配置文件。

### 运行项目

```bash
python app/manage.py runserver
```

## 开发规范

- 代码风格：遵循PEP 8规范
- 提交信息：使用语义化提交信息
- 测试覆盖率：保持在80%以上

## 许可证

MIT License
