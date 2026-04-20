---
name: "wecom-api"
description: "企业微信 OpenAPI 接口调用专家。支持查询/管理通讯录、客户联系、审批、打卡等 40+ 模块。激活场景：用户提到'查询员工'、'推送消息'、'获取客户'、'审批申请'、'统计考勤'。触发词：wecom, 企业微信, OpenAPI, userid, corpid, 扫码登录。"
metadata:
  tags: [wecom, api, enterprise-wechat, automation, crm]
---

# 企业微信 OpenAPI 接口助手

本技能专用于执行企业微信 API 调用。它通过分层索引机制（模块 -> 接口 -> 详情）在保证功能覆盖的同时最小化 Token 消耗。

## 🛠 强制预检清单 (Mandatory)

**在执行任何 API 操作前，必须完成以下检查：**
1. **定位根目录**：确认当前在 `{SKILL_PATH}` (即 `wecom-api` 所在文件夹) 下操作。
2. **校验配置**：读取 `configs/config.json`。
   - 若文件缺失或 `corpid`/`corpsecret` 为空，立即引导用户：`请提供 corpid 和 corpsecret 进行初始化。`
3. **验证连接**：通过 `python3 scripts/call_api.py --token` 确认鉴权通过。

## 📂 智能检索架构

- **L1 模块筛选**：读取 `references/modules_index.json` (关键词匹配模块)。
- **L2 接口定位**：读取 `references/indexes/{module}.json` (路径匹配接口)。
- **L3 参数提取**：读取 `references/modules/{module}.json` (获取 JSON Body 定义)。

## ⌨️ 常用命令与交互示例

### 1. 初始化配置
用户说："初始化企业微信"
模型做：询问 ID/Secret -> 写入 `configs/config.json` -> 运行 `--token` 验证。

### 2. 智能调用 (核心功能)
用户说："查询工号 006174 的信息"
模型推导过程：
- **匹配模块**：`006174` + "信息" → 匹配 `user` 模块。
- **定位接口**：`references/indexes/user.json` → 发现 `/cgi-bin/user/get`。
- **提取参数**：从 "006174" 识别出 `userid: "006174"`。
- **执行**：`python3 scripts/call_api.py --path "/cgi-bin/user/get" --query '{"userid":"006174"}'`

### 3. 参数识别参考表

| 用户输入片段 | 对应 API 字段 | 逻辑说明 |
| :--- | :--- | :--- |
| "给张三发消息" | `touser` / `toall` | 若有多个匹配，优先使用 userid |
| "推送给 100001 应用" | `agentid` | 数字型 ID 通常对应应用 ID |
| "查询客户 12345" | `external_userid` | 客户查询需区分内部 userid |

## 🚀 核心执行工具：scripts/call_api.py

- **获取 Token**：`python3 scripts/call_api.py --token`
- **GET 调用**：`python3 scripts/call_api.py --path "{path}" --query '{json_params}'`
- **POST 调用**：`python3 scripts/call_api.py --path "{path}" --method "POST" --body-raw '{json_body}'`

## ⚠️ 避坑指南
- **不要猜测字段**：必须查阅 `references/modules/` 下的 JSON 定义确认参数类型。
- **Token 过期**：脚本会自动刷新，模型无需手动处理 42001 错误。
- **权限问题**：返回 60011 时，请提示用户在企业微信后台检查该应用的权限范围。
