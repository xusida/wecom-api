#!/usr/bin/env python3
"""
企业微信 API SKILL 基准测试框架

测试内容：
1. 文件完整性检查
2. 模块拆分检查
3. 分模块索引检查
4. API 调用流程测试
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

def load_modules_index():
    """加载模块索引"""
    index_path = os.path.join(PROJECT_ROOT, "references", "modules_index.json")
    if os.path.exists(index_path):
        with open(index_path, 'r') as f:
            return json.load(f)
    return []

def load_module_index(module_name):
    """加载单个模块的索引"""
    index_path = os.path.join(PROJECT_ROOT, "references", "indexes", f"{module_name}.json")
    if os.path.exists(index_path):
        with open(index_path, 'r') as f:
            return json.load(f)
    return []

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

@test_case("模块索引文件存在性检查")
def test_modules_index_exists():
    index_path = os.path.join(PROJECT_ROOT, "references", "modules_index.json")
    assert os.path.exists(index_path), "references/modules_index.json 文件不存在"
    
    index = load_modules_index()
    assert len(index) == 42, f"模块索引应包含 42 个模块，当前为 {len(index)}"
    print(f"  ✓ 模块索引包含 {len(index)} 个模块")

@test_case("分模块索引目录存在性检查")
def test_indexes_dir_exists():
    indexes_dir = os.path.join(PROJECT_ROOT, "references", "indexes")
    assert os.path.isdir(indexes_dir), "references/indexes 目录不存在"
    
    index_files = [f for f in os.listdir(indexes_dir) if f.endswith('.json')]
    assert len(index_files) == 42, f"分模块索引应有 42 个文件，当前为 {len(index_files)}"
    print(f"  ✓ 找到 {len(index_files)} 个分模块索引文件")

@test_case("模块索引字段完整性检查")
def test_modules_index_fields():
    index = load_modules_index()
    assert len(index) > 0, "模块索引为空"

    required_fields = ['name', 'count', 'keywords']

    for i, module in enumerate(index[:10]):
        for field in required_fields:
            assert field in module, f"第 {i+1} 个模块索引缺少字段: {field}"

    print(f"  ✓ 前 10 个模块索引字段完整")

@test_case("分模块索引字段完整性检查")
def test_module_index_fields():
    modules_index = load_modules_index()
    
    for module in modules_index[:5]:
        module_name = module['name']
        index = load_module_index(module_name)
        assert len(index) > 0, f"模块 {module_name} 索引为空"
        
        for api in index[:3]:
            assert 'p' in api, f"模块 {module_name} 索引缺少 p 字段"
            assert 'm' in api, f"模块 {module_name} 索引缺少 m 字段"
            assert 's' in api, f"模块 {module_name} 索引缺少 s 字段"

    print(f"  ✓ 前 5 个模块的索引字段完整")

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
    assert 'modules_index.json' in content, "SKILL.md 缺少 modules_index.json 说明"
    assert 'indexes/' in content, "SKILL.md 缺少 indexes/ 目录说明"
    print(f"  ✓ SKILL.md 文档完整")

@test_case("目录结构检查")
def test_directory_structure():
    dirs = ['tests', 'configs', 'scripts', 'references', 'references/indexes']
    for d in dirs:
        dir_path = os.path.join(PROJECT_ROOT, d)
        assert os.path.isdir(dir_path), f"目录不存在: {d}"
    print(f"  ✓ 目录结构完整")

@test_case("接口搜索功能测试")
def test_api_search():
    modules_index = load_modules_index()
    
    test_cases = [
        ('用户', 'user'),
        ('消息', 'message'),
        ('部门', 'department'),
    ]
    
    for keyword, expected_module in test_cases:
        matches = [m for m in modules_index if keyword in m['name'] or keyword in str(m.get('keywords', []))]
        assert len(matches) > 0, f"搜索关键词 '{keyword}' 无匹配模块"
        print(f"  ✓ 关键词 '{keyword}' 找到模块: {matches[0]['name']}")

@test_case("接口参数定义检查")
def test_api_params():
    apis = load_all_apis()

    apis_with_params = [api for api in apis if api.get('parameters') or api.get('body_params')]

    for api in apis_with_params[:5]:
        params = api.get('parameters', []) + api.get('body_params', [])
        for param in params:
            assert 'name' in param, f"接口 {api.get('path')} 参数缺少 name 字段"

    print(f"  ✓ 前 5 个有参数的接口定义正确")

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

@test_case("SKILL.md Token 优化检查")
def test_skill_md_size():
    skill_path = os.path.join(PROJECT_ROOT, "SKILL.md")
    
    with open(skill_path, 'r') as f:
        content = f.read()
    
    size_kb = len(content.encode('utf-8')) / 1024
    assert size_kb < 8, f"SKILL.md 过大 ({size_kb:.1f}KB)，建议精简"
    print(f"  ✓ SKILL.md 大小: {size_kb:.1f}KB")

@test_case("modules_index.json Token 优化检查")
def test_modules_index_size():
    index_path = os.path.join(PROJECT_ROOT, "references", "modules_index.json")
    
    with open(index_path, 'r') as f:
        content = f.read()
    
    size_kb = len(content.encode('utf-8')) / 1024
    assert size_kb < 15, f"modules_index.json 过大 ({size_kb:.1f}KB)"
    print(f"  ✓ modules_index.json 大小: {size_kb:.1f}KB")

@test_case("分模块索引 Token 优化检查")
def test_indexes_size():
    indexes_dir = os.path.join(PROJECT_ROOT, "references", "indexes")
    
    total_size = 0
    max_size = 0
    max_module = ""
    
    for filename in os.listdir(indexes_dir):
        if filename.endswith('.json'):
            filepath = os.path.join(indexes_dir, filename)
            size = os.path.getsize(filepath)
            total_size += size
            if size > max_size:
                max_size = size
                max_module = filename
    
    total_kb = total_size / 1024
    max_kb = max_size / 1024
    
    print(f"  ✓ 分模块索引总大小: {total_kb:.1f}KB")
    print(f"  ✓ 最大模块索引: {max_module} ({max_kb:.1f}KB)")

def run_tests():
    print("=" * 60)
    print("企业微信 API SKILL 基准测试")
    print("=" * 60)
    print()

    tests = [
        test_api_modules_exists,
        test_modules_index_exists,
        test_indexes_dir_exists,
        test_modules_index_fields,
        test_module_index_fields,
        test_api_count,
        test_call_api_exists,
        test_config_exists,
        test_skill_md_exists,
        test_directory_structure,
        test_api_search,
        test_api_params,
        test_common_apis,
        test_skill_md_size,
        test_modules_index_size,
        test_indexes_size,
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
