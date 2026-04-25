# Key 保险箱 🔐

> 一个简单的本地账号备忘录工具 — 专为批量注册账号场景设计

## 📖 功能简介

注册一堆 QQ 邮箱、测试账号？密码都设成一样的，但账号要一个个复制粘贴？

这个工具就是为这个场景做的：

- ✅ **3 个分类标签页**（工作 / 个人 / 测试）
- ✅ **每个分类独立密码**，一键复制到剪贴板
- ✅ **账号列表一键复制**，省去手动选中复制
- ✅ **实时搜索**，账号多了也不怕找不到
- ✅ **本地存储**，数据完全在你电脑上，不联网

## 🚀 快速开始

### 方式一：直接运行 exe（推荐）

1. 到 [Releases](../../releases) 下载 `KeySafe.exe`
2. 放到任意文件夹（数据文件 `accounts_data.json` 会保存在 exe 同目录）
3. 双击运行

### 方式二：源码运行

```bash
git clone https://github.com/WZX5888z/key-safe.git
cd key-safe
python key_safe.py
```

依赖：仅需 Python 3.x（使用标准库 tkinter，无需额外安装）

### 方式三：自己打包 exe

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name KeySafe key_safe.py
```

打包后的 exe 在 `dist/KeySafe.exe`。

## 🖱️ 使用说明

1. 启动后默认显示「工作」标签页
2. 点击「**设置密码**」为当前分类设置统一密码（首次使用必须设置）
3. 点击「**添加账号**」录入账号（如：`abc123@qq.com`）
4. 注册时：
   - 点账号旁的「**复制**」按钮 → 粘贴到注册页的账号框
   - 点上方「**复制密码**」按钮 → 粘贴到密码框
5. 账号多了用顶部「**搜索**」框过滤

## 📂 数据存储

- 所有数据存在 `accounts_data.json`（与脚本/exe 同目录）
- 密码使用 **Base64 编码**（避免肉眼直接看到，但**不是加密**）
- 文件可手动备份、迁移

> ⚠️ **安全提示**：本工具仅适合临时账号、测试账号场景。重要账号（银行、主邮箱等）请使用 KeePass、1Password 等专业密码管理器。

## 🛠️ 技术栈

- Python 3.x
- Tkinter（GUI，Python 自带）
- JSON（数据存储）
- Base64（密码简单编码）

## 📁 项目结构

```
key-safe/
├── key_safe.py          # 主程序
├── README.md            # 说明文档
├── LICENSE              # MIT 协议
├── .gitignore
└── build_exe.bat        # 一键打包脚本（Windows）
```

## 📜 License

MIT
