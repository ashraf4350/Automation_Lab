import os
import subprocess
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")

def execute():
    print("🚀 جاري الرفع...")
    result = subprocess.run("git add . && git commit -m 'Update' && git push origin main", shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ تم الرفع بنجاح!")
    else:
        print("⚠️ خطأ، هذه هي رسالة النظام:")
        print(result.stderr)

if __name__ == "__main__":
    execute()
