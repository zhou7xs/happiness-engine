# 幸福引擎发布操作步骤

## 📁 第一步：创建发布目录结构

在您的电脑上创建以下目录结构：

```
happiness-engine/
├── src/
│   └── happiness_engine.py          # 主程序文件
├── docs/
│   ├── README.md                   # 项目文档
│   ├── INSTALL.md                  # 安装指南
│   ├── VERSION.txt                 # 版本信息
│   └── LICENSE                     # 开源协议
├── tests/
│   └── test_fixed.py               # 测试脚本
├── run.bat                         # Windows启动脚本
├── run.sh                          # Unix启动脚本
└── RELEASE_INFO.txt                # 发布信息
```

## 🎯 第二步：GitHub 发布（推荐）

### 1. 注册GitHub账号
- 访问 https://github.com
- 注册或登录账号

### 2. 创建新仓库
1. 点击右上角的 "+" 按钮
2. 选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `happiness-engine`
   - **Description**: `幸福引擎 - 智能分润计算系统`
   - **Public**: 选择公开
   - **Add a README file**: 可以勾选（我们已经有了）

### 3. 上传文件
**方法A: 网页上传（适合少量文件）**
1. 点击 "Add file" → "Upload files"
2. 拖拽或选择文件
3. 填写提交信息：
   - "Add happiness-engine v1.0.0 release files"
4. 点击 "Commit changes"

**方法B: Git上传（推荐）**
1. 在本地安装 Git
2. 右键项目文件夹，选择 "Git Bash Here"
3. 执行以下命令：

```bash
# 初始化Git仓库
git init
git add .
git commit -m "Initial release: happiness-engine v1.0.0"

# 添加远程仓库（替换您的用户名）
git remote add origin https://github.com/YOUR_USERNAME/happiness-engine.git

# 推送到GitHub
git push -u origin main
```

### 4. 创建GitHub Release
1. 进入仓库页面
2. 点击 "Releases" → "Create a new release"
3. 填写Release信息：
   - **Tag version**: `v1.0.0`
   - **Release title**: `幸福引擎 v1.0.0`
   - **Describe this release**: 
     ```
     🎉 幸福引擎首次正式发布！

     ✨ 主要特性：
     - 🛒 完整的订单管理系统
     - 💰 智能分润计算引擎
     - 🎯 拼单聚合功能
     - 🚚 配送管理系统
     - 📊 经营报告生成

     🔧 技术规格：
     - Python 3.7+ 兼容
     - 零外部依赖
     - 高性能内存计算
     ```
4. 点击 "Publish release"

## 📦 第三步：Gitee发布（国内备份）

### 1. 注册Gitee账号
- 访问 https://gitee.com
- 注册或登录

### 2. 创建仓库
1. 点击右上角 "+" → "新建仓库"
2. 填写信息：
   - **仓库名称**: `happiness-engine`
   - **路径**: `happiness-engine`
   - **简介**: `幸福引擎 - 智能分润计算系统`
   - **是否公开**: 选择公开

### 3. 从GitHub导入
1. 在Gitee创建页面选择"导入已有仓库"
2. 输入GitHub仓库地址：
   `https://github.com/YOUR_USERNAME/happiness-engine.git`
3. 点击"导入"

## 🐧 第四步：GitLab发布（企业备份）

### 1. 注册GitLab
- 访问 https://gitlab.com
- 注册或登录

### 2. 创建项目
1. 点击 "New Project"
2. 选择 "Create blank project"
3. 填写：
   - **Project name**: `happiness-engine`
   - **Project slug**: `happiness-engine`
   - **Description**: `幸福引擎 - 智能分润计算系统`
   - **Visibility**: Public

### 3. 从GitHub镜像
```bash
# 添加GitLab远程仓库
git remote add gitlab https://gitlab.com/YOUR_USERNAME/happiness-engine.git

# 推送到GitLab
git push gitlab main
```

## 🌟 第五步：PyPI发布（Python包管理器）

### 1. 准备setup.py
在项目根目录创建 `setup.py`：

```python
from setuptools import setup, find_packages

setup(
    name="happiness-engine",
    version="1.0.0",
    author="Happiness Engine Team",
    author_email="support@happiness-engine.com",
    description="幸福引擎 - 智能分润计算系统",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/YOUR_USERNAME/happiness-engine",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[],  # 零依赖
    keywords="profit-sharing, business, engine, stall, economy",
    project_urls={
        "Bug Reports": "https://github.com/YOUR_USERNAME/happiness-engine/issues",
        "Source": "https://github.com/YOUR_USERNAME/happiness-engine",
        "Documentation": "https://github.com/YOUR_USERNAME/happiness-engine/blob/main/docs/README.md",
    },
)
```

### 2. 注册PyPI账号
- 访问 https://pypi.org
- 注册账号并验证邮箱

### 3. 构建和上传
```bash
# 安装构建工具
pip install build twine

# 构建包
python -m build

# 上传到PyPI
twine upload dist/*
```

## 📋 第六步：发布检查清单

### ✅ 发布前检查
- [ ] 所有文件已上传
- [ ] README.md 显示正常
- [ ] 安装文档完整
- [ ] 测试脚本可运行
- [ ] 版本信息正确

### ✅ 发布后验证
- [ ] GitHub Release 创建成功
- [ ] 下载链接可用
- [ ] 测试用户可以克隆
- [ ] 文档链接正常
- [ ] 社区反馈渠道畅通

## 📊 第七步：推广和分享

### 1. 技术社区分享
- **知乎**: 发布技术文章介绍
- **CSDN**: 发布代码分享
- **掘金**: 发布技术解析
- **SegmentFault**: 发布Q&A

### 2. 开源社区推广
- **GitHub**: 添加topics标签
- **Awesome列表**: 申请收录
- **Reddit**: 在r/Python社区分享
- **Hacker News**: 技术讨论

### 3. 社交媒体推广
- **微博**: 分享项目信息
- **Twitter**: 发布技术动态
- **LinkedIn**: 专业网络分享
- **微信**: 技术群分享

## 📞 第八步：维护和支持

### 1. 设置Issues模板
在GitHub仓库创建 `.github/ISSUE_TEMPLATE/` 目录：
- `bug_report.md` - Bug报告模板
- `feature_request.md` - 功能请求模板
- `question.md` - 问题咨询模板

### 2. 设置Pull Request模板
创建 `PULL_REQUEST_TEMPLATE.md`

### 3. 定期维护
- 回复用户反馈
- 更新文档
- 修复Bug
- 发布新版本

## 🎯 操作示例

### 完整的Git操作示例
```bash
# 1. 初始化项目
cd happiness-engine
git init

# 2. 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/happiness-engine.git

# 3. 添加所有文件
git add .

# 4. 提交代码
git commit -m "feat: initial release v1.0.0

- 幸福引擎首次正式发布
- 完整的分润计算功能
- 拼单和配送管理系统
- 详细的文档和测试"

# 5. 推送到GitHub
git push -u origin main

# 6. 创建标签
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

### 批量上传脚本示例
```python
# upload_helper.py
import os
import requests

# GitHub API上传（需要Token）
def upload_to_github(files):
    # 实现GitHub API上传逻辑
    pass

# 批量上传处理
def batch_upload():
    files_to_upload = [
        'src/happiness_engine.py',
        'docs/README.md',
        'docs/INSTALL.md',
        'docs/LICENSE',
        'tests/test_fixed.py'
    ]
    # 处理上传逻辑
    pass
```

---

按照以上步骤操作，您就可以成功发布幸福引擎到各个平台！🎉