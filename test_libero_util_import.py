#!/usr/bin/env python
"""
测试 libero_util 模块的导入
"""

import sys
import os

# 添加 libero_util 目录到路径
script_dir = os.path.dirname(os.path.abspath(__file__))
libero_util_dir = os.path.join(script_dir, "worldvla", "libero_util")
sys.path.insert(0, libero_util_dir)

print("=" * 60)
print("测试 libero_util 模块导入")
print("=" * 60)

print(f"\n1. 添加路径: {libero_util_dir}")

print("\n2. 测试导入 robot_utils:")
try:
    from robot_utils import DATE, DATE_TIME
    print(f"   ✓ robot_utils 导入成功")
    print(f"   DATE: {DATE}")
    print(f"   DATE_TIME: {DATE_TIME}")
except ImportError as e:
    print(f"   ✗ robot_utils 导入失败: {e}")
    sys.exit(1)

print("\n3. 测试导入 libero_utils:")
try:
    from libero_utils import (
        get_libero_dummy_action,
        get_libero_env,
    )
    print(f"   ✓ libero_utils 导入成功")
except ImportError as e:
    print(f"   ✗ libero_utils 导入失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n4. 测试 libero 模块:")
try:
    from libero.libero import benchmark
    print(f"   ✓ libero.libero.benchmark 导入成功")
except ImportError as e:
    print(f"   ✗ libero.libero.benchmark 导入失败: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("所有导入测试通过！")
print("=" * 60)

