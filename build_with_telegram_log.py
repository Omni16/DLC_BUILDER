import os
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

INTERVAL = 60
SECRET_NAMES = (
    "TELEGRAM_BOT_TOKEN", "PRIVATE_REPO_KEY", "DLC_KEYSTORE_BASE64",
    "DLC_STORE_PASSWORD", "DLC_KEY_ALIAS", "DLC_KEY_PASSWORD",
)


def main():
    mode = os.environ["BUILD_TYPE"]
    task = {"debug": "assembleDebug", "release": "assembleRelease"}[mode]
    log = Path(f"{mode}_build.log")
    env = os.environ.copy()
    token = env.pop("TELEGRAM_BOT_TOKEN", "")
    chat = env.pop("TELEGRAM_CHAT_ID", "")
    secrets = sorted({part.encode() for name in SECRET_NAMES
                      for part in os.getenv(name, "").splitlines() if part}, key=len, reverse=True)
    stop = threading.Event()
    run = f"Run #{env['GITHUB_RUN_ID']} ({mode})"

    def send(path, status):
        filename = f"dlc-{env['GITHUB_RUN_ID']}-{mode}.log"
        try:
            response = subprocess.run(
                ["curl", "--silent", "--fail", "--max-time", "30", "--config", "-",
                 "--form-string", f"chat_id={chat}", "--form-string", f"caption={run}: {status}",
                 "--form", f"document=@{path.name};filename={filename}"],
                input=f'url = "https://api.telegram.org/bot{token}/sendDocument"\n',
                text=True, cwd=path.parent, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            if response.returncode == 0:
                return True
        except OSError:
            pass
        print("::warning::Không gửi được file log qua Telegram; xem log trên GitHub Actions.", flush=True)
        return False

    def send_progress():
        sent_size = 0
        with tempfile.TemporaryDirectory() as tmp:
            snapshot = Path(tmp) / "progress.log"
            while not stop.wait(INTERVAL):
                size = log.stat().st_size
                if size > sent_size:
                    shutil.copyfile(log, snapshot)
                    if not stop.is_set() and send(snapshot, "đang build; log tích lũy"):
                        sent_size = size

    with log.open("wb") as file, subprocess.Popen(
        ["./gradlew", task, "--no-daemon", "--stacktrace", "--console=plain"],
        cwd="DLC_SOURCE", env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    ) as gradle:
        sender = None
        if token and chat:
            sender = threading.Thread(target=send_progress)
            sender.start()
        try:
            for line in gradle.stdout:
                for secret in secrets:
                    line = line.replace(secret, b"***")
                file.write(line)
                file.flush()
                sys.stdout.buffer.write(line)
                sys.stdout.buffer.flush()
            status = gradle.wait()
        finally:
            stop.set()
            if sender:
                sender.join()

    if token and chat and log.stat().st_size:
        send(log, "log đầy đủ; build thành công" if status == 0 else "log đầy đủ; build thất bại")
    return status


if __name__ == "__main__":
    sys.exit(main())
