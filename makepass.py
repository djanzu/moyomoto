import secrets
import string

def generate_secure_password(length=12):
    """
    指定された長さの強力なパスワードを生成する関数
    """
    # 使用する文字の集合（英字大小、数字、記号）
    alphabet = string.ascii_letters + string.digits + string.punctuation

    # secretsモジュールを使って、暗号学的に強いランダムな文字を選択して結合
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    
    return password

# --- 実行部分 ---
print("--- 生成されたパスワード ---")
for i in range(3):
    pw = generate_secure_password(12)
    print(f"{i+1}: {pw}")


