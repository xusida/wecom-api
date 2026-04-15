# References 目录

本目录存放 SKILL 参考资料和数据文件。

## 文件说明

| 文件 | 说明 |
|------|------|
| modules/ | API 模块拆分目录（42 个模块，510 个接口） |
| modules_summary.json | 模块统计摘要 |
| tags_mapping.json | 模块-标签映射关系 |

## 模块统计

- **总模块数**: 42
- **总 API 数**: 510

### 主要模块

| 模块 | 说明 | API 数量 |
|------|------|---------|
| external_contact | 外部联系人 | 90 |
| school | 智慧校园 | 36 |
| oa | 办公自动化 | 34 |
| service | 服务商 | 29 |
| kf | 微信客服 | 28 |
| wedrive | 微盘 | 27 |
| report | 统计报表 | 24 |
| user | 用户管理 | 19 |
| license | 许可 | 19 |
| exmail | 企业邮箱 | 19 |
| corpgroup | 企业互联 | 16 |
| wedoc | 微文档 | 14 |
| checkin | 打卡 | 9 |
| living | 直播 | 9 |
| devicedata | 设备数据 | 8 |
| batch | 批量操作 | 7 |
| tag | 标签管理 | 7 |
| media | 媒体文件 | 7 |
| agent | 应用管理 | 7 |
| department | 部门管理 | 6 |
| linkedcorp | 互联企业 | 6 |
| externalpay | 外部支付 | 6 |
| export | 导出 | 5 |
| meeting | 会议 | 5 |
| msgaudit | 消息审计 | 5 |
| appchat | 群聊 | 4 |
| payment | 企业支付 | 4 |
| group_welcome | 群欢迎语 | 4 |
| card | 微信卡券 | 4 |
| health | 健康 | 4 |
| idconvert | ID转换 | 4 |
| calendar | 日历 | 4 |
| journal | 日志 | 5 |
| schedule | 日程 | 7 |
| approval | 审批 | 3 |
| vacation | 假期 | 3 |
| menu | 自定义菜单 | 3 |
| misc | 杂项 | 7 |
| ... | 其他模块 | ... |

## 模块内 API 结构

modules/{module}.json 结构：
```json
[
  {
    "path": "/cgi-bin/user/get",
    "method": "GET",
    "summary": "获取用户详情",
    "description": "...",
    "tags": ["服务端API", "企业内部开发"],
    "parameters": [...],
    "body_params": [...],
    "need_auth": true
  },
  ...
]
```

## 字段说明

| 字段 | 说明 |
|------|------|
| path | API 路径 |
| method | 请求方法 (GET/POST) |
| summary | 接口摘要 |
| description | 接口详细描述 |
| tags | 分类标签 |
| parameters | URL 查询参数 |
| body_params | 请求体参数 |
| need_auth | 是否需要 access_token |

## 关键词检索表

根据用户查询关键词，快速定位相关模块文件。

### 模块定位参考

| 查询关键词 | 推荐模块 |
|-----------|---------|
| 用户、成员、员工、User | user |
| 消息、推送、发送、Send | message |
| 部门、组织架构、Department | department |
| 外部客户、客户、联系人、ExternalContact | external_contact |
| 客服、接待、CustomerService | kf |
| 日程、会议、请假、Schedule | oa, meeting |
| 打卡、考勤、Checkin | checkin |
| 直播、观看、Living | living |
| 校园、家长、学生、学校、School | school |
| 文件、文档、微盘、Wedrive | wedrive, wedoc |
| 朋友圈、动态、Moment | moment_strategy |
| 客户群、群聊、GroupChat | groupchat |
| 标签、Tag | tag |
| 应用、Agent | agent |
| 媒体、图片、视频、Media | media |
| 报销、Expense | corp |
| 审批、Approval | approval |
| 日志、Journal | journal |
| 会议室、MeetingRoom | meetingroom |
| 许可、License | license |
| 企业邮箱、Exmail | exmail |
| 支付、Redpack、付款 | payment, externalpay |
| 打卡数据、设备、Device | device, devicedata |
| 智慧硬件、Hardware、OpenHw | openhw, hardware |

## tags_mapping.json

模块与标签的映射关系：
```json
{
  "user": ["服务端API", "企业内部开发", "第三方应用开发"],
  "kf": ["服务端API", "企业内部开发", "第三方应用开发"],
  ...
}
```

## modules_summary.json

模块统计摘要：
```json
{
  "total_modules": 42,
  "total_apis": 510,
  "modules": [
    {"name": "external_contact", "api_count": 90, "file": "external_contact.json"},
    ...
  ]
}
```

## 更新方式

如需更新接口索引，请重新生成模块文件。