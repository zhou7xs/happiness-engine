#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
幸福引擎上传助手 - 自动化发布工具
"""

import os
import subprocess
import json
from datetime import datetime

class UploadHelper:
    """上传助手类"""
    
    def __init__(self, project_name="happiness-engine", version="1.0.0"):
        self.project_name = project_name
        self.version = version
        self.github_repo = ""
        self.gitee_repo = ""
        self.gitlab_repo = ""
    
    def setup_git_repo(self, github_username, platform="github"):
        """设置Git仓库地址"""
        if platform == "github":
            self.github_repo = f"https://github.com/{github_username}/{self.project_name}.git"
        elif platform == "gitee":
            self.gitee_repo = f"https://gitee.com/{github_username}/{self.project_name}.git"
        elif platform == "gitlab":
            self.gitlab_repo = f"https://gitlab.com/{github_username}/{self.project_name}.git"
    
    def initialize_git(self):
        """初始化Git仓库"""
        print("🔧 初始化Git仓库...")
        
        commands = [
            ["git", "init"],
            ["git", "config", "user.name", "Happiness Engine"],
            ["git", "config", "user.email", "support@happiness-engine.com"],
            ["git", "add", "."],
            ["git", "commit", "-m", f"feat: initial release v{self.version}\n\n- 幸福引擎首次正式发布\n- 完整的分润计算功能\n- 拼单和配送管理系统\n- 详细的文档和测试"]
        ]
        
        for cmd in commands:
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
                if result.returncode == 0:
                    print(f"  ✅ {' '.join(cmd)}")
                else:
                    print(f"  ❌ {' '.join(cmd)}: {result.stderr}")
            except Exception as e:
                print(f"  ❌ 错误: {e}")
    
    def push_to_github(self, username):
        """推送到GitHub"""
        print("🚀 推送到GitHub...")
        
        repo_url = f"https://github.com/{username}/{self.project_name}.git"
        
        commands = [
            ["git", "remote", "add", "origin", repo_url],
            ["git", "push", "-u", "origin", "main"],
            ["git", "tag", "-a", f"v{self.version}", "-m", f"Release version {self.version}"],
            ["git", "push", "origin", f"v{self.version}"]
        ]
        
        for cmd in commands:
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
                if result.returncode == 0:
                    print(f"  ✅ {' '.join(cmd)}")
                else:
                    print(f"  ❌ {' '.join(cmd)}: {result.stderr}")
            except Exception as e:
                print(f"  ❌ 错误: {e}")
    
    def create_release_info(self):
        """创建发布信息文件"""
        release_info = f"""# 幸福引擎 v{self.version} 发布信息

## 📦 发布详情
- **版本**: {self.version}
- **发布日期**: {datetime.now().strftime('%Y-%m-%d')}
- **发布类型**: 正式版
- **Python要求**: 3.7+

## ✨ 主要特性
- 🛒 完整的订单管理系统
- 💰 智能分润计算引擎
- 🎯 拼单聚合功能
- 🚚 配送管理系统
- 📊 经营报告生成

## 🔧 技术规格
- **零外部依赖**: 仅使用Python标准库
- **高性能**: 内存计算，响应时间<10ms
- **跨平台**: Windows/macOS/Linux全支持
- **开源协议**: MIT License

## 🚀 快速开始
\`\`\`bash
# 克隆仓库
git clone https://github.com/USERNAME/happiness-engine.git
cd happiness-engine

# 运行测试
python src/happiness_engine.py
\`\`\`

## 📋 文件清单
- `src/happiness_engine.py` - 核心引擎
- `docs/README.md` - 项目文档
- `docs/INSTALL.md` - 安装指南
- `docs/LICENSE` - 开源协议
- `tests/test_fixed.py` - 测试脚本

## 🔗 相关链接
- **GitHub仓库**: https://github.com/USERNAME/happiness-engine
- **文档**: https://github.com/USERNAME/happiness-engine/blob/main/docs/README.md
- **Issues**: https://github.com/USERNAME/happiness-engine/issues
- **技术支持**: support@happiness-engine.com

---
**幸福引擎 - 让每一份努力都有收获 💫**
"""
        
        with open("RELEASE_NOTES.md", "w", encoding="utf-8") as f:
            f.write(release_info)
        
        print("📄 创建发布说明: RELEASE_NOTES.md")
        return release_info
    
    def check_files(self):
        """检查必要文件"""
        print("📋 检查发布文件...")
        
        required_files = [
            "happiness_engine.py",
            "README.md", 
            "INSTALL.md",
            "VERSION.txt",
            "LICENSE"
        ]
        
        missing_files = []
        for file in required_files:
            if not os.path.exists(file):
                missing_files.append(file)
        
        if missing_files:
            print(f"  ❌ 缺少文件: {', '.join(missing_files)}")
            return False
        else:
            print("  ✅ 所有必要文件都存在")
            return True
    
    def create_upload_script(self, github_username):
        """创建上传脚本"""
        script_content = f"""@echo off
echo 幸福引擎自动上传脚本
echo ========================

set GITHUB_USERNAME={github_username}
set PROJECT_NAME=happiness-engine
set VERSION=1.0.0

echo 正在初始化Git仓库...
git init
git config user.name "Happiness Engine"
git config user.email "support@happiness-engine.com"

echo 正在添加文件...
git add .
git commit -m "feat: initial release v%VERSION%"

echo 正在添加远程仓库...
git remote add origin https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%.git

echo 正在推送到GitHub...
git push -u origin main

echo 正在创建版本标签...
git tag -a v%VERSION% -m "Release version %VERSION%"
git push origin v%VERSION%

echo.
echo ✅ 上传完成！
echo 📦 GitHub仓库: https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%
echo 🎯 请创建GitHub Release: https://github.com/%GITHUB_USERNAME%/%PROJECT_NAME%/releases/new
echo.
pause
"""
        
        with open("upload_to_github.bat", "w", encoding="utf-8") as f:
            f.write(script_content)
        
        print("📝 创建上传脚本: upload_to_github.bat")
    
    def generate_complete_guide(self):
        """生成完整指南"""
        guide = f"""# 幸福引擎完整发布指南

## 🎯 立即开始发布

### 方法1: 使用自动脚本（推荐）
1. 双击运行 `upload_to_github.bat`
2. 输入您的GitHub用户名
3. 等待上传完成

### 方法2: 手动Git命令
```bash
# 1. 初始化Git仓库
git init
git config user.name "Happiness Engine"
git config user.email "support@happiness-engine.com"

# 2. 添加文件并提交
git add .
git commit -m "feat: initial release v1.0.0"

# 3. 添加远程仓库（替换YOUR_USERNAME）
git remote add origin https://github.com/YOUR_USERNAME/happiness-engine.git

# 4. 推送代码
git push -u origin main

# 5. 创建版本标签
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

### 方法3: 网页上传
1. 访问 https://github.com/new
2. 创建仓库 `happiness-engine`
3. 上传所有文件
4. 创建Release `v1.0.0`

## 📋 GitHub Release创建步骤
1. 进入仓库页面
2. 点击 "Releases" → "Create a new release"
3. 填写信息：
   - Tag: `v1.0.0`
   - Title: `幸福引擎 v1.0.0`
   - Description: 复制 `RELEASE_NOTES.md` 内容
4. 点击 "Publish release"

## 🔗 重要链接
- GitHub仓库: https://github.com/YOUR_USERNAME/happiness-engine
- Release页面: https://github.com/YOUR_USERNAME/happiness-engine/releases
- Issues: https://github.com/YOUR_USERNAME/happiness-engine/issues

## ✅ 发布成功后
1. 分享GitHub链接到技术社区
2. 在PyPI发布Python包（可选）
3. 在Gitee创建镜像（可选）
4. 编写推广文章（可选）

---
*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        with open("COMPLETE_GUIDE.md", "w", encoding="utf-8") as f:
            f.write(guide)
        
        print("📚 创建完整指南: COMPLETE_GUIDE.md")

def main():
    """主函数"""
    print("=== 幸福引擎上传助手 ===\n")
    
    helper = UploadHelper()
    
    # 检查文件
    if not helper.check_files():
        print("❌ 请先准备所有必要文件")
        return
    
    # 获取GitHub用户名
    github_username = input("请输入您的GitHub用户名: ").strip()
    if not github_username:
        print("❌ GitHub用户名不能为空")
        return
    
    print(f"\n🎯 准备发布到GitHub用户: {github_username}")
    
    # 创建发布信息
    helper.create_release_info()
    
    # 创建上传脚本
    helper.create_upload_script(github_username)
    
    # 生成完整指南
    helper.generate_complete_guide()
    
    print(f"\n✨ 准备完成！")
    print(f"📝 自动上传脚本: upload_to_github.bat")
    print(f"📄 发布说明: RELEASE_NOTES.md")
    print(f"📚 完整指南: COMPLETE_GUIDE.md")
    
    choice = input(f"\n是否现在运行自动上传脚本? (y/n): ").strip().lower()
    if choice == 'y':
        print(f"🚀 启动自动上传...")
        subprocess.run(["upload_to_github.bat"], shell=True)
    else:
        print(f"📋 手动运行步骤:")
        print(f"1. 双击 upload_to_github.bat")
        print(f"2. 或参考 COMPLETE_GUIDE.md 中的手动步骤")
    
    print(f"\n🎉 发布准备完成！")

if __name__ == "__main__":
    main()