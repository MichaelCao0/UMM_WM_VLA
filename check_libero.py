#!/usr/bin/env python
"""
LIBERO 安装诊断脚本
用于检查 LIBERO 是否正确安装到当前 Python 环境
"""

import sys
import os

def check_libero():
    print("=" * 60)
    print("LIBERO 安装诊断")
    print("=" * 60)
    
    # 1. 检查 Python 环境
    print(f"\n1. Python 环境信息:")
    print(f"   Python 版本: {sys.version}")
    print(f"   Python 路径: {sys.executable}")
    print(f"   Python 路径列表:")
    for p in sys.path:
        print(f"     - {p}")
    
    # 2. 尝试导入 libero
    print(f"\n2. 尝试导入 libero 模块:")
    try:
        import libero
        print(f"   ✓ libero 导入成功")
        print(f"   libero 位置: {libero.__file__}")
        print(f"   libero 版本: {getattr(libero, '__version__', '未知')}")
    except ImportError as e:
        print(f"   ✗ libero 导入失败: {e}")
        print(f"   错误类型: {type(e).__name__}")
        return False
    
    # 3. 尝试导入 libero.libero
    print(f"\n3. 尝试导入 libero.libero:")
    try:
        from libero import libero as libero_module
        print(f"   ✓ libero.libero 导入成功")
        print(f"   位置: {libero_module.__file__}")
    except ImportError as e:
        print(f"   ✗ libero.libero 导入失败: {e}")
        return False
    
    # 4. 尝试导入 libero.libero.benchmark
    print(f"\n4. 尝试导入 libero.libero.benchmark:")
    try:
        from libero.libero import benchmark
        print(f"   ✓ libero.libero.benchmark 导入成功")
        print(f"   位置: {benchmark.__file__}")
    except ImportError as e:
        print(f"   ✗ libero.libero.benchmark 导入失败: {e}")
        print(f"   错误详情: {type(e).__name__}: {e}")
        return False
    
    # 5. 检查 LIBERO 目录
    print(f"\n5. 检查 LIBERO 目录结构:")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    libero_dir = os.path.join(script_dir, "LIBERO")
    if os.path.exists(libero_dir):
        print(f"   ✓ LIBERO 目录存在: {libero_dir}")
        
        # 检查关键文件
        key_files = [
            "setup.py",
            "libero/__init__.py",
            "libero/libero/__init__.py",
            "libero/libero/benchmark/__init__.py",
        ]
        for key_file in key_files:
            file_path = os.path.join(libero_dir, key_file)
            if os.path.exists(file_path):
                print(f"   ✓ {key_file} 存在")
            else:
                print(f"   ✗ {key_file} 不存在")
    else:
        print(f"   ✗ LIBERO 目录不存在: {libero_dir}")
    
    # 6. 检查 pip 安装的包
    print(f"\n6. 检查 pip 安装的 libero 包:")
    try:
        import subprocess
        result = subprocess.run(
            [sys.executable, "-m", "pip", "show", "libero"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("   ✓ libero 已通过 pip 安装")
            for line in result.stdout.split('\n'):
                if line.strip():
                    print(f"     {line}")
        else:
            print("   ✗ libero 未通过 pip 安装")
            print(f"   错误: {result.stderr}")
    except Exception as e:
        print(f"   ✗ 无法检查 pip 安装状态: {e}")
    
    print("\n" + "=" * 60)
    print("诊断完成")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = check_libero()
    sys.exit(0 if success else 1)

