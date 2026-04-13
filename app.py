"""
AI 聊天后端 - 使用 Flask + 智谱 API
安装依赖：pip install flask flask-cors zhipuai python-dotenv
运行：python app.py
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import zhipuai
import os

# 加载 .env 文件中的环境变量
load_dotenv()

app = Flask(__name__, static_folder=".")
CORS(app)

# 从环境变量读取 API Key
ZHIPUAI_API_KEY = os.environ.get("ZHIPUAI_API_KEY")

# 检查 API Key 是否设置
if not ZHIPUAI_API_KEY:
    print("⚠️  警告：请先设置智谱 API Key！")
    print("📌 请在项目根目录创建 .env 文件，并添加：")
    print("   ZHIPUAI_API_KEY=你的智谱API_KEY")
    print("📌 或在命令行设置环境变量：export ZHIPUAI_API_KEY=你的密钥")

SYSTEM_PROMPT = """你是一个友好、聪明的 AI 助手。
你会用简洁清晰的中文回答问题，
并在合适时使用 emoji 让对话更生动。"""

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        messages = data.get("messages", [])
        
        if not messages:
            return jsonify({"error": "消息不能为空"}), 400
        
        if not ZHIPUAI_API_KEY:
            return jsonify({"error": "服务器未配置 API Key"}), 500
        
        client = zhipuai.ZhipuAI(api_key=ZHIPUAI_API_KEY)
        
        response = client.chat.completions.create(
            model="glm-4",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *messages  # 直接传递完整历史记录
            ],
            temperature=0.7,
            top_p=0.7,
            max_tokens=1024
        )
        
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})
    
    except Exception as e:
        return jsonify({"error": f"服务器错误: {str(e)}"}), 500

if __name__ == "__main__":
    print("🚀 AI 聊天服务器启动中...")
    print("🌐 访问 http://localhost:5000 开始聊天\n")
    app.run(debug=True, port=5000)