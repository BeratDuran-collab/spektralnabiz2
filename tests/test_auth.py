import sys, time
sys.path.insert(0, "tests/stubs"); sys.path.insert(0, ".")
import auth

assert not hasattr(auth, "google_start_url")
assert not hasattr(auth, "google_finish")
print("Google OAuth kodu ve callback devre dışı: OK")

print(auth.ERRORS["WEAK_PASSWORD"], auth.EMAIL_RE.match("a@b.co") is not None, auth.EMAIL_RE.match("ab@c") is None)
# --- doğrulama kodu
uid, email = "u1", "A@b.co"
slot = int(time.time() // auth.OTP_SLOT)
c = auth._otp(uid, email, slot)
assert len(c) == 6 and auth._code_valid(uid, email, c) and auth._code_valid(uid, "a@b.co", c)
assert not auth._code_valid(uid, email, "000000" if c != "000000" else "111111")
assert not auth._code_valid("u2", email, c)
assert auth._code_valid(uid, email, auth._otp(uid, email, slot - 1)) and not auth._code_valid(uid, email, auth._otp(uid, email, slot - 2))
assert auth._verified_sig(uid, "A@b.co") == auth._verified_sig(uid, "a@b.co") != auth._verified_sig("u2", "a@b.co")
# Existing accounts remain verified when AUTH_SIGNING_SECRET is introduced, provided the old secret remains configured.
legacy = "legacy-signing-secret"
auth.st.secrets["GOOGLE_CLIENT_SECRET"] = legacy
auth.st.secrets.pop("AUTH_SIGNING_SECRET", None)
old_signature = auth._verified_sig(uid, email)
auth.st.secrets["AUTH_SIGNING_SECRET"] = "new-independent-auth-signing-secret"
assert auth._verified_signature_matches(uid, email, old_signature)
auth.st.secrets.pop("GOOGLE_CLIENT_SECRET", None)
auth.st.secrets.pop("AUTH_SIGNING_SECRET", None)
print("e-posta doğrulama kodu / imza / eski hesap geçişi: OK")

# Admin role is granted only to configured Firebase-verified email identities.
assert auth.admin_email_allowed("DEV1@example.com")
assert not auth.admin_email_allowed("visitor@example.com")
auth._set_user({"localId": "dev-uid", "email": "dev2@example.com", "idToken": "token", "refreshToken": "refresh"})
assert auth.st.session_state.auth_user["is_admin"] is True
auth._set_user({"localId": "user-uid", "email": "visitor@example.com", "idToken": "token", "refreshToken": "refresh"})
assert auth.st.session_state.auth_user["is_admin"] is False
print("admin allowlist / rol ataması: OK")

source = open("auth.py", encoding="utf-8").read()
assert "Google ile devam et" not in source
assert "st.query_params" not in source
assert 'st.tabs(["Giriş yap", "Hesap oluştur", "Admin"])' in source
print("giriş arayüzü e-posta/şifre ile sınırlı: OK")
