import requests
import json

# 配置
sonar_url = "http://localhost:9000"
project_key = "voice-python-proj"   # 你的项目 Key
token = "sqp_6aba4bb2fbbc7f207d37a6ee0c81ec80b6627ad2"

# API URL
api_url = f"{sonar_url}/api/measures/component"

# 查询指标
params = {
    "component": project_key,
    "metricKeys": "bugs,vulnerabilities,code_smells,coverage,duplicated_lines_density"
}

# 调用 API
response = requests.get(api_url, params=params, auth=(token, ""))
data = response.json()

# 保存为 JSON 文件
with open("sonar_report.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("SonarQube 扫描报告已导出为 sonar_report.json")