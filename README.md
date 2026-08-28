# JPG/PNG/ICO 转换器

一个简单易用的命令行工具，用于 **JPG/JPEG、PNG 与 ICO 图片格式之间的转换**，支持单个文件与整个文件夹批量处理。

## 功能特性

- 🔄 **格式转换**：JPG/PNG → ICO、ICO → JPG/PNG 四种模式
- 📁 **批量处理**：输入文件或文件夹均可，文件夹自动转换其中所有匹配的文件
- 📐 **保持原图尺寸**：转 ICO 时保持原尺寸（超出 ICO 格式上限 256×256 时自动等比缩放）；ICO 转出时取图标内最大的图像
- 🎨 **透明处理**：转 PNG 保留透明通道；转 JPG 时透明区域自动填充白色背景（JPG 不支持透明）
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
| `png2ico` | PNG → ICO |
| `ico2jpg` | ICO → JPG |
| `ico2png` | ICO → PNG |

### 示例

```bash
# 单个文件，输出到同目录（只改扩展名）
python jpg_ico_converter.py jpg2ico photo.jpg
python jpg_ico_converter.py png2ico logo.png

# 单个文件，指定输出路径
python jpg_ico_converter.py ico2png icon.ico icon.png
python jpg_ico_converter.py ico2jpg icon.ico icon.jpg

# 批量转换整个文件夹（输出到另一个文件夹）
python jpg_ico_converter.py jpg2ico ./images ./icons

# 指定 JPG 输出质量（1-100，默认 90）
python jpg_ico_converter.py ico2jpg icon.ico icon.jpg -q 95
```

## 转换规则

| 转换方向 | 规则 |
| --- | --- |
| JPG/PNG → ICO | 保持原图尺寸；超过 256×256 时自动等比缩放到 256 以内（ICO 格式上限） |
| ICO → JPG | 取 ICO 内最大的图像；透明区域以白色填充 |
| ICO → PNG | 取 ICO 内最大的图像；保留透明通道 |

## 常见问题

**为什么 JPG/PNG 转成 ICO 后变小了？**
ICO 格式最大支持 256×256，更大的图片会自动等比缩放。

**ICO 里的透明区域转成 JPG 后为什么变白了？**
JPG 格式不支持透明通道，工具会以白色背景填充，这是 JPG 的固有限制。需要保留透明请使用 `ico2png`。

**输出位置如何确定？**
不指定输出时，结果生成在与输入相同的位置、仅更换扩展名；指定输出时，单个文件视为输出文件路径，文件夹（或批量转换）视为输出目录（不存在会自动创建）。

## 项目结构

```text
jpg-ico-converter/
├── jpg_ico_converter.py   # 主程序
└── README.md              # 项目说明
```
