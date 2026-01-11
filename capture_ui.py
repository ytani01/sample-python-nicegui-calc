
import subprocess
import time
import os
import signal
import shutil
import tempfile

def main():
    with open('main.py', 'r') as f:
        content = f.read()
    
    temp_main = content.replace('port=8080', 'port=8082')
    with open('main_temp.py', 'w') as f:
        f.write(temp_main)

    print("Starting application on port 8082...")
    # uv run で main_temp.py を実行し、バックグラウンドで起動
    # stdout/stderr をリダイレクトせず、プロセスとして管理する
    app_process = subprocess.Popen(['uv', 'run', 'python', 'main_temp.py'],
                                   shell=False) # shell=False で Popen の動作を安定させる
    
    # サーバーの起動を待機
    time.sleep(10)
    
    print("Capturing screenshot...")
    # shot-scraper を使用してスクリーンショットを撮影
    try:
        subprocess.run([
            'uv', 'tool', 'run', 'shot-scraper', 'shot', 'http://localhost:8082',
            '-o', 'calculator_screenshot.png', '--wait', '5000' # wait を長くする
        ], check=True, timeout=70) # timeout も長くする
        print("Screenshot saved as calculator_screenshot.png")
    except Exception as e:
        print(f"Error capturing screenshot: {e}")
    finally:
        # アプリケーションプロセスを終了
        if app_process.poll() is None: # プロセスがまだ実行中か確認
            app_process.terminate()
            try:
                app_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                app_process.kill()
        
        # 一時ファイルを削除
        if os.path.exists('main_temp.py'):
            os.remove('main_temp.py')

if __name__ == "__main__":
    main()
