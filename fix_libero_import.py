#!/usr/bin/env python
"""
修复 LIBERO 导入问题的脚本
检查并修复 LIBERO 包的导入问题
"""

import os
import sys
import subprocess

def check_and_fix():
    print("=" * 60)
    print("LIBERO 导入问题修复脚本")
    print("=" * 60)
    
    # 1. 检查 LIBERO 目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    libero_dir = os.path.join(script_dir, "LIBERO")
    libero_package_dir = os.path.join(libero_dir, "libero")
    
    print(f"\n1. 检查 LIBERO 目录结构:")
    print(f"   LIBERO 目录: {libero_dir}")
    print(f"   libero 包目录: {libero_package_dir}")
    
    # 2. 检查顶层 __init__.py
    top_init = os.path.join(libero_package_dir, "__init__.py")
    print(f"\n2. 检查顶层 __init__.py:")
    if os.path.exists(top_init):
        print(f"   ✓ 找到: {top_init}")
    else:
        print(f"   ✗ 未找到: {top_init}")
        print(f"   创建顶层 __init__.py...")
        with open(top_init, 'w') as f:
            f.write('"""LIBERO package."""\n')
        print(f"   ✓ 已创建")
    
    # 3. 检查子包
    print(f"\n3. 检查子包:")
    subpackages = ['libero', 'lifelong', 'configs']
    for subpkg in subpackages:
        subpkg_dir = os.path.join(libero_package_dir, subpkg)
        subpkg_init = os.path.join(subpkg_dir, "__init__.py")
        if os.path.exists(subpkg_dir):
            if os.path.exists(subpkg_init):
                print(f"   ✓ {subpkg}: {subpkg_init}")
            else:
                print(f"   ⚠ {subpkg}: 目录存在但缺少 __init__.py")
        else:
            print(f"   ✗ {subpkg}: 目录不存在")
    
    # 4. 重新安装
    print(f"\n4. 重新安装 LIBERO:")
    try:
        # 卸载
        print("   卸载旧版本...")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "uninstall", "-y", "libero"],
            capture_output=True,
            text=True,
            cwd=libero_dir
        )
        
        # 安装
        print("   重新安装...")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-e", "."],
            capture_output=True,
            text=True,
            cwd=libero_dir
        )
        
        if result.returncode == 0:
            print("   ✓ 安装成功")
        else:
            print(f"   ✗ 安装失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"   ✗ 安装过程出错: {e}")
        return False
    
    # 5. 验证导入
    print(f"\n5. 验证导入:")
    try:
        import libero
        print(f"   ✓ import libero 成功")
        print(f"   libero 位置: {libero.__file__}")
    except ImportError as e:
        print(f"   ✗ import libero 失败: {e}")
        return False
    
    try:
        from libero.libero import benchmark
        print(f"   ✓ from libero.libero import benchmark 成功")
    except ImportError as e:
        print(f"   ✗ from libero.libero import benchmark 失败: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("修复完成！")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = check_and_fix()
    sys.exit(0 if success else 1)

