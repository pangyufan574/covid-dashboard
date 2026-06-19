# COVID-19 Dashboard 🦠

OWID COVID-19 数据下载工具 - 轻松下载 Our World in Data 的完整 COVID-19 数据集。

## 功能特性 ✨

- ⚡ 快速下载完整的 OWID COVID-19 数据集
- 📊 包含全球所有国家和地区的数据
- 🔄 支持命令行和 Python 调用
- 📝 详细的错误处理和日志输出
- 🎯 灵活的输出路径配置

## 数据包含内容 📈

OWID COVID-19 数据集包含：
- 确诊病例数
- 死亡人数
- 恢复人数
- 检测数据
- 疫苗接种数据
- 住院和重症监护数据
- 以及更多指标...

详细信息见：https://covid.ourworldindata.org/

## 安装 🛠️

### 前置要求
- Python 3.6+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法 📖

### 方法 1：命令行运行

**基础用法（下载到当前目录）**
```bash
python download_covid_data.py
```

**指定输出路径**
```bash
python download_covid_data.py -o data/owid-covid-data.csv
```

**静默模式（不显示详细信息）**
```bash
python download_covid_data.py -q
```

**查看帮助**
```bash
python download_covid_data.py -h
```

### 方法 2：在 Python 中导入使用

```python
from download_covid_data import download_covid_data

# 下载到指定位置
success = download_covid_data(output_path="data/covid.csv", verbose=True)

if success:
    print("数据下载成功！")
else:
    print("数据下载失败！")
```

## 输出示例 🎯

```
🔄 开始下载 OWID COVID-19 数据...
📥 源地址: https://covid.ourworldindata.org/data/owid-covid-data.csv
💾 保存路径: owid-covid-data.csv
✅ 下载完成！
📊 文件大小: 45.23 MB
⏰ 下载时间: 2026-06-19 14:59:30
```

## 数据字段 📋

CSV 文件包含以下主要字段：
- `iso_code`: 国家 ISO 代码
- `continent`: 大陆
- `location`: 国家/地区名称
- `date`: 日期
- `total_cases`: 累计确诊
- `new_cases`: 新增确诊
- `total_deaths`: 累计死亡
- `new_deaths`: 新增死亡
- `people_vaccinated`: 已接种人数
- `people_fully_vaccinated`: 完全接种人数
- 更多字段...

## 常见问题 ❓

**Q: 下载需要多长时间？**
A: 取决于网络速度，通常 1-5 分钟。文件大小约 40-50 MB。

**Q: 数据多久更新一次？**
A: OWID 通常每天更新数据。

**Q: 如何自动定期下载？**
A: 可以使用 cron (Linux/Mac) 或 Task Scheduler (Windows) 定期运行脚本。

**Q: 下载失败怎么办？**
A: 检查网络连接，确认磁盘空间充足，然后重试。

## 定期自动下载 🔄

### Linux / macOS (使用 cron)

编辑 crontab：
```bash
crontab -e
```

添加以下行（每天早上 6 点下载）：
```
0 6 * * * cd /path/to/covid-dashboard && python download_covid_data.py -o data/owid-covid-data.csv
```

### Windows (使用 Task Scheduler)

1. 打开任务计划程序
2. 创建基本任务
3. 设置触发器为每日
4. 操作中设置程序为 `python.exe`
5. 添加参数：`download_covid_data.py -o data/owid-covid-data.csv`
6. 工作目录设置为项目根目录

## 许可证 📄

MIT License

## 相关资源 🔗

- [Our World in Data - COVID-19](https://covid.ourworldindata.org/)
- [OWID GitHub](https://github.com/owid/covid-19-data)
- [数据可视化](https://covid.ourworldindata.org/)

## 贡献 🤝

欢迎提交 Issue 和 Pull Request！

---

⭐ 如果这个项目对您有帮助，请考虑给个 Star！
