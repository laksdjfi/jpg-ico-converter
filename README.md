# JPG/ICO 转换器

一个简单易用的命令行工具，用于 **JPG/JPEG 与 ICO 图片格式的双向转换**，支持单个文件与整个文件夹批量处理。

## 功能特性

- 🔄 **双向转换**：`jpg2ico`（JPG → ICO）与 `ico2jpg`（ICO → JPG）
- 📁 **批量处理**：输入文件或文件夹均可，文件夹自动转换其中所有匹配的文件
- 📐 **保持原图尺寸**：JPG → ICO 保持原尺寸（超出 ICO 格式上限 256×256 时自动等比缩放）；ICO → JPG 取图标内最大的图像
- 🎨 **透明处理**：ICO 的透明区域转 JPG 时自动填充白色背景（JPG 不支持透明）
- 🌏 **中文友好**：Windows 控制台中文输出无乱码，错误提示清晰
- ⚙️ **可调质量**：`-q` 参数控制 JPG 输出质量（1–100）

## 环境要求

- Python 3.8+
- [Pillow](https://python-pillow.org/)（图像处理库）

## 安装

```bash
pip install pillow
```

## 使用方法

```text
python jpg_ico_converter.py <模式> <输入文件或文件夹> [输出文件或文件夹] [-q 质量]
```

| 模式 | 说明 |
| --- | --- |
| `jpg2ico` | JPG/JPEG → ICO |
| `ico2jpg` | ICO → JPG |

### 示例

```bash
# 单个文件，输出到同目录（只改扩展名）
python jpg_ico_converter.py jpg2ico photo.jpg

# 单个文件，指定输出路径
python jpg_ico_converter.py ico2jpg icon.ico icon.jpg

# 批量转换整个文件夹（输出到另一个文件夹）
python jpg_ico_converter.py jpg2ico ./images ./icons

# 指定 JPG 输出质量（1-100，默认 90）
python jpg_ico_converter.py ico2jpg icon.ico icon.jpg -q 95
```

## 转换规则

| 转换方向 | 规则 |
| --- | --- |
| JPG → ICO | 保持原图尺寸；超过 256×256 时自动等比缩放到 256 以内（ICO 格式上限） |
| ICO → JPG | 取 ICO 内最大的图像；透明区域以白色填充 |

## 常见问题

**为什么 JPG 转成 ICO 后变小了？**
ICO 格式最大支持 256×256，更大的图片会自动等比缩放。

**ICO 里的透明区域转成 JPG 后为什么变白了？**
JPG 格式不支持透明通道，工具会以白色背景填充，这是 JPG 的固有限制。

**输出位置如何确定？**
不指定输出时，结果生成在与输入相同的位置、仅更换扩展名；指定输出时，单个文件视为输出文件路径，文件夹（或批量转换）视为输出目录（不存在会自动创建）。

## 项目结构

```text
jpg-ico-converter/
├── jpg_ico_converter.py   # 主程序
└── README.md              # 项目说明
```
