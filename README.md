# MeetHere - 场馆预约系统

一个基于 Spring Boot 的体育场馆预约管理平台，提供场馆浏览、在线预约、用户管理和公告发布等功能，附带完整的软件测试文档与自动化测试用例。

## 功能特性

- **用户模块**：注册、登录、个人信息管理
- **场馆模块**：场馆浏览、场地详情查看（含开放时间、地址、价格等）
- **预约模块**：在线预约场馆、查看预约订单、预约状态管理（未审核/已审核/已完成/失效）
- **公告模块**：查看系统公告、管理员发布/编辑公告
- **留言模块**：用户留言互动
- **管理后台**：管理员对用户、场馆、预约、公告、留言的全面管理

## 技术栈

| 层级       | 技术                                         |
| ---------- | -------------------------------------------- |
| 后端框架   | Spring Boot 2.2.2 + Spring Data JPA          |
| 前端模板   | Thymeleaf + Bootstrap + jQuery               |
| 数据库     | MySQL 8.0                                    |
| 构建工具   | Maven                                        |
| JDK        | Java 8                                      |
| 自动化测试 | Selenium 3.141 + Pytest (Python)            |
| 单元测试   | JUnit 5 + Spring Boot Test                   |

## 项目结构

```
SoftwareTesting-MeetHere-master/
├── src/main/java/com/meethere/
│   ├── controller/          # 控制层（admin/ 管理后台 + user/ 用户端）
│   ├── dao/                 # 数据访问层
│   ├── entity/              # 实体类（User, Venue, Order, News, Message）
│   ├── service/             # 业务逻辑层
│   ├── utils/               # 工具类
│   └── MeetHereApplication.java
├── src/main/resources/
│   ├── templates/           # Thymeleaf HTML 模板
│   │   ├── admin/           # 管理后台页面
│   │   └── layout/          # 公共布局（header, footer, left）
│   ├── static/              # 静态资源（CSS, JS, fonts, images）
│   └── application.yml     # 应用配置
├── src/test/java/com/meethere/  # Java 单元/集成测试
├── selenium_tests/              # Selenium 自动化测试（Python + Pytest）
│   ├── conftest.py             # 测试配置与 fixtures
│   ├── test_01_user.py         # 用户管理测试
│   ├── test_02_venue.py        # 场馆管理测试
│   ├── test_03_order.py        # 预约管理测试
│   ├── test_04_news.py         # 公告管理测试
│   └── test_05_message.py      # 留言管理测试
├── report/                     # 测试文档
│   ├── new report/             # 测试报告、测试用例、测试计划、需求说明书、缺陷报告
│   └── old report/             # 旧版测试文档
├── meethere_db.sql             # 数据库建表脚本与示例数据
└── pom.xml                     # Maven 依赖配置
```

## 快速开始

### 环境要求

- JDK 8+
- Maven 3.6+
- MySQL 8.0+
- Python 3.8+（仅自动化测试需要）
- Chrome 浏览器 + ChromeDriver（仅自动化测试需要）

### 1. 初始化数据库

```bash
# 登录 MySQL，创建数据库并导入
mysql -u root -p < meethere_db.sql
```

### 2. 修改数据库配置

编辑 `src/main/resources/application.yml`，修改数据库连接信息：

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/meethere_db?useSSL=false&characterEncoding=utf8&zeroDateTimeBehavior=CONVERT_To_NULL&serverTimezone=Asia/Shanghai
    username: your_username
    password: your_password
```

### 3. 启动后端服务

```bash
mvn spring-boot:run
```

服务启动后访问：http://localhost:8888

### 4. 运行自动化测试（可选）

```bash
# 安装依赖
pip install selenium pytest

# 确保 ChromeDriver 已配置到 PATH
# 启动项目后，执行测试
cd selenium_tests
pytest -v
```

## 默认账号

| 角色     | 用户名 | 密码  |
| -------- | ------ | ----- |
| 管理员   | admin  | admin |
| 普通用户 | test   | test  |

## 数据库设计

项目包含 5 张核心数据表：

- **user** — 用户信息（用户名、密码、邮箱、手机号、角色）
- **venue** — 场馆信息（名称、描述、地址、价格、开放时间）
- **order** — 预约订单（用户、场馆、预约时段、时长、费用、状态）
- **news** — 系统公告（标题、内容、发布时间）
- **message** — 用户留言（用户、内容、时间、状态）

## 测试覆盖

| 测试类型         | 说明                                   |
| ---------------- | -------------------------------------- |
| 单元测试         | 基于 JUnit 5 的 Controller 层测试       |
| 系统功能测试     | 登录、注册等核心流程的集成测试          |
| Selenium UI 测试 | 基于 Pytest 的端到端自动化测试（5 个模块）|
| 测试文档         | 包含测试计划、测试用例、缺陷报告、测试报告 |

## 许可证

本项目仅用于学习和软件测试教学目的。
