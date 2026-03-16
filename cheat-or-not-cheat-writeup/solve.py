import requests
import random
import hashlib

BASE = "https://cheat-or-not-cheat-production.up.railway.app"

MIN_H = 40
MAX_H = 320

score = 6666
ticks = 12000
data = requests.get(BASE + "/init_session").json()

session_id = data["session_id"]
seed = data["seed"]

print("session:", session_id)
print("seed:", seed)

random.seed(seed)
final_proof = str(seed)

for _ in range(4):
    h = random.randint(MIN_H, MAX_H)
    final_proof = hashlib.sha256(
        f"{final_proof}_{h}".encode()
    ).hexdigest()

for t in range(1, ticks + 1):
    if t % 88 == 0:
        h = random.randint(MIN_H, MAX_H)
        final_proof = hashlib.sha256(
            f"{final_proof}_{h}".encode()
        ).hexdigest()

payload = {
    "session_id": session_id,
    "score": score,
    "ticks": ticks,
    "proof": final_proof
}

headers = {"Content-Type": "application/json"}

r = requests.post(
    BASE + "/request_flag_link",
    json=payload,
    headers=headers,
    timeout=15
)

token = r.json()["one_time_token"]

print("token:", token)

img = requests.get(
    BASE + "/get_flag_image",
    params={"token": token},
    timeout=15
)

open("flag.png", "wb").write(img.content)
print("flag.png saved")
