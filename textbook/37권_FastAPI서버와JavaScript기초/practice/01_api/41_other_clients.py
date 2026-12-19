# 37권 · 8 실습 41 파이썬이 아닌 프로그램에서도 같은 API를 부른다
import json
import shutil
import subprocess

import requests

from server_lib import start_server

REQ = "chat_req.json"
q = json.load(open(REQ, encoding="utf-8"))


def run(title, cmd):
    r = subprocess.run(cmd, capture_output=True, timeout=120)
    out = (r.stdout or r.stderr).decode("utf-8", "replace").strip()
    print(f"[{title}]\n  {out[:110]}")


with start_server("api:app", env={"ENGINE_MODE": "mock"}) as s:
    url = s.base + "/chat"
    r = requests.post(url, json=q, timeout=60)
    print(f"[Python requests]\n  {r.status_code} {r.json()['answer']}")

    run("curl.exe (Windows 기본)", ["curl.exe", "-s", "-X", "POST", url, "-H", "Content-Type: application/json",
                                    "--data-binary", "@" + REQ])

    ps_common = ("[Console]::OutputEncoding = [Text.Encoding]::UTF8; "
                 f"$body = [IO.File]::ReadAllText('{REQ}', [Text.Encoding]::UTF8); ")
    run("PowerShell Invoke-RestMethod (글자 그대로 보냄)", ["powershell", "-NoProfile", "-Command", ps_common +
        f"(Invoke-RestMethod -Method Post -Uri {url} -ContentType 'application/json' -Body $body).answer"])
    run("PowerShell (UTF-8 바이트로 보내고, 받은 바이트도 UTF-8로 읽음)", ["powershell", "-NoProfile", "-Command", ps_common +
        "$bytes = [Text.Encoding]::UTF8.GetBytes($body); "
        f"$r = Invoke-WebRequest -UseBasicParsing -Method Post -Uri {url} -ContentType 'application/json; charset=utf-8' -Body $bytes; "
        "$text = [Text.Encoding]::UTF8.GetString($r.RawContentStream.ToArray()); ($text | ConvertFrom-Json).answer"])

    if shutil.which("node"):
        run("Node.js fetch (call_api.js)", ["node", "call_api.js", s.base])
    else:
        print("[Node.js] node 명령이 없습니다 (9 실습 1에서 설치)")
