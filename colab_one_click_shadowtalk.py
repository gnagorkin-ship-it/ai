"""One-click Google Colab bootstrap for ShadowTalk MVP.

Usage in Colab:
1) Upload this file or clone repo.
2) Run: `!python colab_one_click_shadowtalk.py`
3) Follow prompts for bot token (and optional ngrok token).

Script will:
- install backend dependencies
- generate backend/.env
- start FastAPI on :8000
- open ngrok tunnel
- smoke-test key API endpoints
- optionally start Telegram bot polling
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
ENV_FILE = BACKEND / ".env"


def run(cmd: list[str], cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    print("\n$", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd, check=check, text=True, capture_output=True)


def print_out(cp: subprocess.CompletedProcess[str]) -> None:
    if cp.stdout.strip():
        print(cp.stdout.strip())
    if cp.stderr.strip():
        print(cp.stderr.strip())


def ensure_deps() -> None:
    print("[1/6] Installing Python dependencies...")
    cp = run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=BACKEND)
    print_out(cp)
    cp2 = run([sys.executable, "-m", "pip", "install", "nest_asyncio", "pyngrok"])
    print_out(cp2)


def write_env(bot_token: str) -> None:
    print("[2/6] Writing backend/.env...")
    ENV_FILE.write_text(
        f"DATABASE_URL=sqlite:///./shadowtalk.db\nTELEGRAM_BOT_TOKEN={bot_token}\n",
        encoding="utf-8",
    )
    print(f"Created: {ENV_FILE}")


def start_api() -> subprocess.Popen[str]:
    print("[3/6] Starting FastAPI (uvicorn) on 0.0.0.0:8000...")
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=BACKEND,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(3)
    if proc.poll() is not None:
        raise RuntimeError("FastAPI process exited early. Check logs.")
    print(f"API PID: {proc.pid}")
    return proc


def open_tunnel(ngrok_token: str | None) -> str:
    print("[4/6] Opening ngrok tunnel...")
    from pyngrok import ngrok

    if ngrok_token:
        ngrok.set_auth_token(ngrok_token)
    tunnel = ngrok.connect(8000, "http")
    url = tunnel.public_url
    print("Public URL:", url)
    return url


def smoke_test(base_url: str) -> None:
    print("[5/6] Running API smoke tests...")
    import requests

    root = requests.get(f"{base_url}/", timeout=20)
    root.raise_for_status()
    print("GET / =>", root.json())

    login_payload = {"telegram_id": "123456789", "username": "colab", "first_name": "Colab"}
    login = requests.post(f"{base_url}/auth/login", json=login_payload, timeout=20)
    login.raise_for_status()
    user = login.json()
    print("POST /auth/login =>", user)

    post_payload = {
        "author_id": user["id"],
        "content": "Hello from one-click Colab",
        "mood": "chill",
        "tags": "colab,mvp",
        "image": None,
    }
    create_post = requests.post(f"{base_url}/posts/create", json=post_payload, timeout=20)
    create_post.raise_for_status()
    print("POST /posts/create =>", create_post.json())

    posts = requests.get(f"{base_url}/posts", timeout=20)
    posts.raise_for_status()
    print("GET /posts => count", len(posts.json()))


def start_bot() -> subprocess.Popen[str]:
    print("[6/6] Starting Telegram bot polling...")
    proc = subprocess.Popen(
        [sys.executable, "-m", "app.services.bot"],
        cwd=BACKEND,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(2)
    if proc.poll() is not None:
        raise RuntimeError("Bot process exited early. Verify TELEGRAM_BOT_TOKEN.")
    print(f"Bot PID: {proc.pid}")
    return proc


def main() -> None:
    print("=== ShadowTalk One-Click Colab Bootstrap ===")
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN") or input("Enter TELEGRAM_BOT_TOKEN: ").strip()
    ngrok_token = os.getenv("NGROK_AUTHTOKEN") or input("Enter NGROK_AUTHTOKEN (or press Enter to skip): ").strip()
    ngrok_token = ngrok_token or None

    ensure_deps()
    write_env(bot_token)
    api_proc = start_api()
    public_url = open_tunnel(ngrok_token)
    smoke_test(public_url)

    run_bot = (input("Start Telegram bot polling now? [y/N]: ").strip().lower() == "y")
    bot_proc = start_bot() if run_bot else None

    summary = {
        "public_url": public_url,
        "api_pid": api_proc.pid,
        "bot_pid": bot_proc.pid if bot_proc else None,
        "next_steps": [
            "Open {public_url}/docs for Swagger UI",
            "Send /start to your bot in Telegram",
            "Keep this runtime alive while testing",
        ],
    }
    print("\n=== READY ===")
    print(json.dumps(summary, indent=2))
    print("\nPress Ctrl+C to stop processes.")

    try:
        while True:
            time.sleep(5)
            if api_proc.poll() is not None:
                raise RuntimeError("API process stopped unexpectedly.")
            if bot_proc and bot_proc.poll() is not None:
                raise RuntimeError("Bot process stopped unexpectedly.")
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        for proc in (bot_proc, api_proc):
            if proc and proc.poll() is None:
                os.kill(proc.pid, signal.SIGTERM)
        try:
            from pyngrok import ngrok

            ngrok.kill()
        except Exception:
            pass
        print("Stopped all processes.")


if __name__ == "__main__":
    main()
