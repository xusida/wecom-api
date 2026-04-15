#!/usr/bin/env python3
"""
企业微信 API SKILL 基准测试框架

测试内容：
1. 文件完整性检查
2. 模块拆分检查
3. API 调用流程测试
"""

import json
import os
import sys
import time
from typing import Dict, List, Tuple

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_RESULTS = []

def load_all_apis():
    """从 modules 目录加载所有 API"""
    apis = []
    modules_dir = os.path.join(PROJECT_ROOT, "references", "modules")
    if os.path.isdir(modules_dir):
        for filename in os.listdir(modules_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(modules_dir, filename)
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        apis.extend(data)
    return apis

class TestResult:
    def __init__(self, name: str, passed: bool, message: str = "", duration: float = 0):
        self.name = name
        self.passed = passed
        self.message = message
        self.duration = duration

    def to_dict(self):
        return {
            "name": self.name,
            "passed": self.passed,
            "message": self.message,
            "duration": f"{self.duration:.3f}s"
        }

def test_case(name: str):
    def decorator(func):
        def wrapper(*args, **kwargs):
            start = time.time()
            try:
                func(*args, **kwargs)
                duration = time.time() - start
                result = TestResult(name, True, "通过", duration)
            except AssertionError as e:
                duration = time.time() - start
                result = TestResult(name, False, str(e), duration)
            except Exception as e:
                duration = time.time() - start
                result = TestResult(name, False, f"异常: {str(e)}", duration)
            TEST_RESULTS.append(result)
            return result
        return wrapper
    return decorator

@test_case("API 模块目录存在性检查")
def test_api_modules_exists():
    modules_dir = os.path.join(PROJECT_ROOT, "references", "modules")
    assert os.path.isdir(modules_dir), "references/modules 目录不存在"

    module_files = [f for f in os.listdir(modules_dir) if f.endswith('.json')]
    assert len(module_files) > 0, "modules 目录为空"

    print(f"  ✓ 找到 {len(module_files)} 个模块文件")

@test_case("API 索引字段完整性检查")
def test_api_index_fields():
    apis = load_all_apis()
    assert len(apis) > 0, "未找到任何 API"

    required_fields = ['path', 'method', 'summary']

    for i, api in enumerate(apis[:10]):
        for field in required_fields:
            assert field in api, f"第 {i+1} 个接口缺少字段: {field}"

    print(f"  ✓ 前 10 个接口字段完整")

@test_case("API 总数检查")
def test_api_count():
    apis = load_all_apis()
    assert len(apis) == 510, f"API 总数应为 510，当前为 {len(apis)}"
    print(f"  ✓ 共 {len(apis)} 个 API")

@test_case("call_api.py 脚本存在性检查")
def test_call_api_exists():
    call_api_path = os.path.join(PROJECT_ROOT, "scripts", "call_api.py")
    assert os.path.exists(call_api_path), "scripts/call_api.py 文件不存在"
    print(f"  ✓ scripts/call_api.py 存在")

@test_case("config.json 配置文件检查")
def test_config_exists():
    config_path = os.path.join(PROJECT_ROOT, "configs", "config.json")
    assert os.path.exists(config_path), "configs/config.json 文件不存在"

    with open(config_path, 'r') as f:
        config = json.load(f)

    assert 'corpid' in config, "config.json 缺少 corpid 字段"
    assert 'corpsecret' in config, "config.json 缺少 corpsecret 字段"
    assert 'httpproxy' in config, "config.json 缺少 httpproxy 字段"
    print(f"  ✓ 配置文件字段完整")

@test_case("SKILL.md 文档存在性检查")
def test_skill_md_exists():
    skill_path = os.path.join(PROJECT_ROOT, "SKILL.md")
    assert os.path.exists(skill_path), "SKILL.md 文件不存在"

    with open(skill_path, 'r') as f:
        content = f.read()

    assert '/wecom --help' in content, "SKILL.md 缺少 /wecom --help 说明"
    assert '/wecom list' in content, "SKILL.md 缺少 /wecom list 说明"
    assert '/wecom call' in content, "SKILL.md 缺少 /wecom call 说明"
    print(f"  ✓ SKILL.md 文档完整")

@test_case("目录结构检查")
def test_directory_structure():
    dirs = ['tests', 'configs', 'scripts', 'references']
    for d in dirs:
        dir_path = os.path.join(PROJECT_ROOT, d)
        assert os.path.isdir(dir_path), f"目录不存在: {d}"
    print(f"  ✓ 目录结构完整")

@test_case("接口搜索功能测试")
def test_api_search():
    apis = load_all_apis()

    keywords = ['用户', '消息', '部门', 'token']

    for keyword in keywords:
        matches = [api for api in apis if keyword in api.get('summary', '') or keyword in api.get('path', '')]
        assert len(matches) > 0, f"搜索关键词 '{keyword}' 无结果"
        print(f"  ✓ 关键词 '{keyword}' 找到 {len(matches)} 个接口")

@test_case("接口参数定义检查")
def test_api_params():
    apis = load_all_apis()

    apis_with_params = [api for api in apis if api.get('parameters') or api.get('body_params')]

    for api in apis_with_params[:5]:
        params = api.get('parameters', []) + api.get('body_params', [])
        for param in params:
            assert 'name' in param, f"接口 {api.get('path')} 参数缺少 name 字段"

    print(f"  ✓ 前 5 个有参数的接口定义正确")

@test_case("GET 接口路径格式检查")
def test_get_api_format():
    apis = load_all_apis()

    get_apis = [api for api in apis if api.get('method') == 'GET']

    for api in get_apis[:10]:
        path = api.get('path', '')
        assert path.startswith('/'), f"GET 接口路径格式错误: {path}"

    print(f"  ✓ 前 10 个 GET 接口路径格式正确")

@test_case("POST 接口路径格式检查")
def test_post_api_format():
    apis = load_all_apis()

    post_apis = [api for api in apis if api.get('method') == 'POST']

    for api in post_apis[:10]:
        path = api.get('path', '')
        assert path.startswith('/'), f"POST 接口路径格式错误: {path}"

    print(f"  ✓ 前 10 个 POST 接口路径格式正确")

@test_case("常用接口存在性检查")
def test_common_apis():
    apis = load_all_apis()

    paths = [api.get('path') for api in apis]

    common_paths = [
        '/cgi-bin/gettoken',
        '/cgi-bin/user/get',
        '/cgi-bin/message/send',
        '/cgi-bin/department/create'
    ]

    for path in common_paths:
        assert path in paths, f"常用接口不存在: {path}"

    print(f"  ✓ 常用接口都存在")

@test_case("tags_mapping.json 检查")
def test_tags_mapping():
    tags_path = os.path.join(PROJECT_ROOT, "references", "tags_mapping.json")
    assert os.path.exists(tags_path), "tags_mapping.json 不存在"

    with open(tags_path, 'r') as f:
        mapping = json.load(f)

    assert len(mapping) > 0, "tags_mapping.json 为空"
    print(f"  ✓ tags_mapping.json 包含 {len(mapping)} 个模块映射")

def run_tests():
    print("=" * 60)
    print("企业微信 API SKILL 基准测试")
    print("=" * 60)
    print()

    tests = [
        test_api_modules_exists,
        test_api_count,
        test_api_index_fields,
        test_call_api_exists,
        test_config_exists,
        test_skill_md_exists,
        test_directory_structure,
        test_tags_mapping,
        test_api_search,
        test_api_params,
        test_get_api_format,
        test_post_api_format,
        test_common_apis,
    ]

    for test in tests:
        test()

    print()
    print("=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    passed = sum(1 for r in TEST_RESULTS if r.passed)
    failed = sum(1 for r in TEST_RESULTS if not r.passed)
    total = len(TEST_RESULTS)

    for result in TEST_RESULTS:
        status = "✓ PASS" if result.passed else "✗ FAIL"
        print(f"{status} | {result.name} ({result.duration})")
        if not result.passed:
            print(f"       {result.message}")

    print()
    print(f"总计: {total} 个测试")
    print(f"通过: {passed} 个")
    print(f"失败: {failed} 个")
    print(f"通过率: {passed/total*100:.1f}%")

    token_cache_path = os.path.join(PROJECT_ROOT, ".token_cache.json")
    if os.path.exists(token_cache_path):
        os.remove(token_cache_path)
        print(f"\n✓ 已清理敏感文件: .token_cache.json")

    config_path = os.path.join(PROJECT_ROOT, "configs", "config.json")
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            config = json.load(f)

        sensitive_fields = ['corpid', 'corpsecret', 'httpproxy']
        cleared = False
        for field in sensitive_fields:
            if config.get(field):
                config[field] = ""
                cleared = True

        if cleared:
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            print(f"✓ 已清理配置文件敏感信息: {', '.join(sensitive_fields)}")

    return failed == 0

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)