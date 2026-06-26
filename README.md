# primary-school-math-bot
小学数学话术生成 Agent，用于家长沟通场景生成专业销售话术。

## 目标

面向爱为舞小学数学正价课的销售/顾问沟通场景，根据以下核心输入输出一段可直接用于家长沟通的话术：

- 年级：支持 `1`-`6` 或 `一年级`-`六年级`
- 地区：如 `北京`、`上海浦东`
- 教材版本：如 `人教版`、`北师大版`、`苏教版`
- 细化标签：如 `计算问题`、`审题问题`、`应用题建模`、`空间几何`、`概念理解`

初期不使用 AI 自动生成题目。所有诊断示例题都来自代码内置固定题库，确保内容边界可控、可审核、可复用。

## 使用示例

```python
from math_talk_agent import generate_sales_talk

response = generate_sales_talk(
    grade="三年级",
    region="上海",
    textbook_version="人教版",
    tags=["计算", "审题"],
)

print(response.speech)
```

`response` 同时包含：

- `speech`：可直接发给家长的话术
- `questions`：本次话术引用的固定题库题目
- `tags`：标准化后的标签

## 开发与测试

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```
