#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
幸福引擎 - 发布包构建脚本
"""

import os
import shutil
import zipfile
from datetime import datetime

def build_release():
    """构建发布包"""
    
    print("=== 幸福引擎发布包构建 ===\n")
    
    # 定义文件列表
    core_files = [
        "happiness_engine.py"
    ]
    
    doc_files = [
        "README.md",
        "INSTALL.md", 
        "VERSION.txt",
        "LICENSE"
    ]
    
    test_files = [
        "test_fixed.py"
    ]
    
    # 创建发布目录
    release_dir = "happiness_engine_v1.0.0"
    if os.path.exists(release_dir):
        shutil.rmtree(release_dir)
    os.makedirs(release_dir)
    
    # 创建子目录
    os.makedirs(os.path.join(release_dir, "src"))
    os.makedirs(os.path.join(release_dir, "docs"))
    os.makedirs(os.path.join(release_dir, "tests"))
    
    print("📁 创建发布目录结构...")
    
    # 复制核心文件
    print("📦 复制核心文件...")
    for file in core_files:
        if os.path.exists(file):
            shutil.copy2(file, os.path.join(release_dir, "src"))
            print(f"  ✅ {file}")
    
    # 复制文档文件
    print("📚 复制文档文件...")
    for file in doc_files:
        if os.path.exists(file):
            shutil.copy2(file, os.path.join(release_dir, "docs"))
            print(f"  ✅ {file}")
    
    # 复制测试文件
    print("🧪 复制测试文件...")
    for file in test_files:
        if os.path.exists(file):
            shutil.copy2(file, os.path.join(release_dir, "tests"))
            print(f"  ✅ {file}")
    
    # 创建快速启动脚本
    print("🚀 创建启动脚本...")
    
    # Windows批处理文件
    with open(os.path.join(release_dir, "run.bat"), "w", encoding="utf-8") as f:
        f.write("""@echo off
echo 幸福引擎 v1.0.0
echo =================
python src\\happiness_engine.py
pause
""")
    
    # Unix Shell脚本
    with open(os.path.join(release_dir, "run.sh"), "w", encoding="utf-8") as f:
        f.write("""#!/bin/bash
echo "幸福引擎 v1.0.0"
echo "=================="
python3 src/happiness_engine.py
""")
    
    print("  ✅ run.bat (Windows)")
    print("  ✅ run.sh (Unix)")
    
    # 创建发布信息文件
    release_info = f"""幸福引擎 v1.0.0 发布包
=======================

构建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
版本类型: 正式发布版

包含文件:
- src/: 核心引擎代码
- docs/: 文档和说明
- tests/: 测试脚本
- run.bat: Windows启动脚本
- run.sh: Unix启动脚本

快速开始:
1. Windows: 双击 run.bat
2. Unix: 运行 chmod +x run.sh && ./run.sh
3. 手动: python src/happiness_engine.py

更多信息请查看 docs/README.md
"""
    
    with open(os.path.join(release_dir, "RELEASE_INFO.txt"), "w", encoding="utf-8") as f:
        f.write(release_info)
    
    print("📄 创建发布信息: RELEASE_INFO.txt")
    
    # 创建ZIP压缩包
    print(f"🗜️  创建压缩包...")
    zip_filename = "happiness_engine_v1.0.0.zip"
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(release_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, release_dir)
                zipf.write(file_path, arcname)
    
    print(f"  ✅ {zip_filename}")
    
    # 显示包信息
    print(f"\n📊 发布包信息:")
    print(f"  📁 临时目录: {release_dir}")
    print(f"  📦 压缩包: {zip_filename}")
    print(f"  📏 文件大小: {os.path.getsize(zip_filename)} 字节")
    
    # 统计文件数量
    total_files = sum([len(files) for r, d, files in os.walk(release_dir)])
    print(f"  📄 文件数量: {total_files}")
    
    print(f"\n✨ 发布包构建完成！")
    print(f"🎯 上传文件: {zip_filename}")
    
    # 清理临时目录
    print(f"🧹 清理临时目录...")
    shutil.rmtree(release_dir)
    print(f"  ✅ 已删除 {release_dir}")
    
    return zip_filename

if __name__ == "__main__":
    try:
        result = build_release()
        print(f"\n🎉 构建成功！发布包: {result}")
    except Exception as e:
        print(f"❌ 构建失败: {e}")
        import traceback
        traceback.print_exc()