import os
import json
import hashlib
from typing import Optional, Dict, Any

from fastapi import FastAPI, Depends, Header, HTTPException
from pydantic import BaseModel, EmailStr
from firebase_admin import credentials, initialize_app, firestore


API_TOKEN = os.environ.get("API_TOKEN", "dev-token")
FIREBASE_SA_JSON = os.environ.get("FIREBASE_SA_JSON")
if not FIREBASE_SA_JSON:
    raise RuntimeError("FIREBASE_SA_JSON not set")

cred = credentials.Certificate(json.loads(FIREBASE_SA_JSON))
fb_app = initialize_app(cred)
db = firestore.client()

app = FastAPI(title="RBPK Backend")


def require_auth(authorization: Optional[str] = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing token")
    token = authorization.split(" ", 1)[1]
    if token != API_TOKEN:
        raise HTTPException(401, "Invalid token")


class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str
    password_hash: str
    email: EmailStr
    rbpk_username: str
    referral_code: Optional[str] = ""
    email_verified: bool = True


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/auth/login")
def auth_login(payload: LoginRequest, _=Depends(require_auth)):
    username = payload.username.strip()
    password = payload.password.strip()
    if not username or not password:
        raise HTTPException(400, "Missing credentials")

    doc = db.collection("users").document(username).get()
    if not doc.exists:
        raise HTTPException(401, "Invalid username or password")
    user = doc.to_dict()
    stored_hash = user.get("password_app")
    if hashlib.sha256(password.encode()).hexdigest() != stored_hash:
        raise HTTPException(401, "Invalid username or password")

    # remove sensitive fields
    user.pop("password_app", None)
    return user


@app.post("/auth/register")
def auth_register(payload: RegisterRequest, _=Depends(require_auth)):
    username = payload.username.strip()
    if not username:
        raise HTTPException(400, "Invalid username")

    if db.collection("users").document(username).get().exists:
        raise HTTPException(400, "Username already exists")

    # unique referral code generation
    def gen_code():
        import random, string
        return ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(8))

    user_referral_code = gen_code()
    while db.collection("users").where("user_referral_code", "==", user_referral_code).limit(1).get():
        user_referral_code = gen_code()

    referred_by_code = ""
    ref_code = (payload.referral_code or "").upper()
    if ref_code:
        ref_q = db.collection("users").where("user_referral_code", "==", ref_code).limit(1).get()
        if ref_q:
            referred_by_code = ref_code

    user_data = {
        "username_app": username,
        "password_app": payload.password_hash,
        "email_app": str(payload.email),
        "rbpk_username": payload.rbpk_username,
        "user_referral_code": user_referral_code,
        "referred_by": referred_by_code,
        "membership": False,
        "created_at": firestore.SERVER_TIMESTAMP,
        "email_verified": payload.email_verified,
        "premium_referrals": 0,
        "total_referrals": 0,
    }
    db.collection("users").document(username).set(user_data)

    # increment referrer total if present
    if referred_by_code:
        try:
            ref_q = db.collection("users").where("user_referral_code", "==", referred_by_code).limit(1).get()
            if ref_q:
                ref_q[0].reference.update({"total_referrals": firestore.Increment(1)})
        except Exception:
            pass

    return {"ok": True, "user_referral_code": user_referral_code}


@app.get("/referrals/summary/{username}")
def referrals_summary(username: str, _=Depends(require_auth)):
    user_doc = db.collection("users").document(username).get()
    if not user_doc.exists:
        raise HTTPException(404, "User not found")
    user = user_doc.to_dict()
    my_code = user.get("user_referral_code", "")

    premium_referrals = 0
    total_referrals = 0
    referred_users = []

    all_users = db.collection("users").get()
    for doc in all_users:
        data = doc.to_dict()
        if data.get("referred_by", "") == my_code:
            total_referrals += 1
            is_premium = data.get("membership", False)
            if is_premium:
                premium_referrals += 1
            referred_users.append({
                "username": doc.id,
                "email": data.get("email_app", "N/A"),
                "membership": is_premium,
                "join_date": data.get("created_at", "Unknown"),
            })

    return {
        "premium_count": premium_referrals,
        "total_count": total_referrals,
        "referred_by": user.get("referred_by", "Direct signup"),
        "referred_users": referred_users,
    }


