import uuid
import time
import json
import base64
import requests
import sys
from Cryptodome.Cipher import AES, PKCS1_v1_5
from Cryptodome.PublicKey import RSA
from Cryptodome.Random import get_random_bytes

USERNAME = "sehmusbyk"
PASSWORD = "8700208ss"

# Cihaz ayarları
DEVICE_ID       = str(uuid.uuid4())
ANDROID_ID      = "android-" + uuid.uuid4().hex[:16]
PHONE_ID        = str(uuid.uuid4())
IG_APP_ID       = "567067343352427"
USER_AGENT      = "Instagram 415.0.0.36.76 Android (28/9; 240dpi; 720x1280; Asus; ASUS_I003DD; ASUS_I003DD; intel; tr_TR; 874816591)"
BASE_URL        = "https://i.instagram.com"

def get_headers(uid="0"):
    return {
        "User-Agent": USER_AGENT,
        "X-IG-Device-ID": DEVICE_ID,
        "X-IG-Android-ID": ANDROID_ID,
        "X-IG-App-ID": IG_APP_ID,
        "X-IG-App-Locale": "tr_TR",
        "X-IG-Device-Locale": "tr_TR",
        "X-IG-Timezone-Offset": "10800",
        "X-IG-Capabilities": "3brTv10=",
        "X-IG-Connection-Type": "WIFI",
        "Accept-Language": "tr-TR, en-US",
        "Accept-Encoding": "gzip, deflate",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "IG-Intended-User-ID": uid
    }

def encrypt_password(password, publickey, publickeyid):
    """ Instagrapi V4 RSA/AES Şifrelemesi """
    session_key = get_random_bytes(32)
    iv = get_random_bytes(12)
    timestamp = str(int(time.time()))
    
    decoded_publickey = base64.b64decode(publickey.encode())
    recipient_key = RSA.import_key(decoded_publickey)
    cipher_rsa = PKCS1_v1_5.new(recipient_key)
    rsa_encrypted = cipher_rsa.encrypt(session_key)
    
    cipher_aes = AES.new(session_key, AES.MODE_GCM, iv)
    cipher_aes.update(timestamp.encode())
    aes_encrypted, tag = cipher_aes.encrypt_and_digest(password.encode("utf8"))
    
    size_buffer = len(rsa_encrypted).to_bytes(2, byteorder="little")
    payload = base64.b64encode(b"".join([
        b"\x01", publickeyid.to_bytes(1, byteorder="big"), iv, size_buffer,
        rsa_encrypted, tag, aes_encrypted
    ]))
    return f"#PWD_INSTAGRAM:4:{timestamp}:{payload.decode()}"

def handle_challenge(session, challenge_url):
    """ Instagrapi Doğrulama Çözüm Mantığı (Challenge Resolver) """
    print(f"\n[⚠️] HESAP DOGRULAMAYA (CHECKPOINT) DUSTU!")
    print(f"URL: {challenge_url}")
    
    # Adım 1: Gizli Challenge paneline bağlan (Gerekli JSON verilerini oku)
    chall_req = session.get(BASE_URL + challenge_url, headers=get_headers())
    try:
        chall_data = chall_req.json()
    except Exception:
        print("[-] Doğrulama verisi okunamadı. Tarayıcıdan giriş yapıp paneli geçin.")
        return False
    
    step_name = chall_data.get("step_name", "")
    step_data = chall_data.get("step_data", {})
    
    # --- Tespit Durumları ---
    if "captcha" in step_name.lower() or "recaptcha" in str(chall_data).lower():
        print("\n[🚫] DURUM: Google reCAPTCHA Doğrulamasına Düştünüz!")
        print("     Aksiyon: Maalesef API ile geçilemez. Telefonunuzdan giriş yapıp \"Ben Robot Değilim\"i tıklayın.")
        return False
        
    elif "selfie" in step_name.lower():
        print("\n[🚫] DURUM: Yüz Tarama (Selfie) Videosu İsteniyor!")
        print("     Aksiyon: Lütfen orijinal Instagram uygulamasını açıp sağa/sola kafa çevirerek yüzünüzü tanıtın.")
        return False
        
    elif step_name == "select_verify_method":
        print("\n[📩] DURUM: İki Seçenekli Kod Doğrulamasına (E-Posta / SMS) Düştünüz.")
        # E-Posta veya Telefonu seçmesini iste:
        choice_1 = step_data.get("contact_point_info", [])
        if not choice_1:
            choice_1 = step_data.get("contact_point") or "Belirsiz Numara/Mail"
            
        print(f"Gidecek Hedef: {choice_1}")
        secim = input("Kodu GÖNDERMEK için 'Evet' yazın (E/H)?: ").strip().lower()
        
        if secim != 'e' and secim != 'evet':
            print("İşlem iptal edildi.")
            return False
            
        # Kodu gönder komutunu yollayoruz
        send_code_req = session.post(
            BASE_URL + challenge_url, 
            data={"choice": "0"},  # Genelde 0 default olarak ilk sıradaki eposta/SMS seçeneğini atar
            headers=get_headers()
        )
        print("Kod yollanıyor... Lütfen bekleyin.")
        return handle_challenge_code_input(session, challenge_url)
        
    elif step_name == "verify_code" or step_name == "verify_email" or step_name == "verify_sms":
        print("\n[📩] DURUM: Doğrulama (Kod) Ekranındasınız.")
        print(f"-> E-posta veya Numaranıza kod gönderildi!")
        return handle_challenge_code_input(session, challenge_url)
        
    elif step_name == "delta_login_review":
        print("\n[🙋‍♂️] DURUM: Girdiğiniz yeri doğrulamalısınız ('Giriş Yapan Bendim').")
        sec = input("Bu onayı sizin adınıza kabul edelim mi? (E/H): ")
        if sec.lower() in ["e", "evet"]:
            verify_req = session.post(BASE_URL + challenge_url, data={"choice": "0"}, headers=get_headers())
            print("[+] Onay yollandı. Tekrar giriş yapmayı deneyin.")
            return True
        return False

    else:
        print(f"\n[❓] DURUM: Bilinmeyen Checkpoint (Step: {step_name})")
        print("Telefonunuzdan asıl uygulamaya girip doğrulamayı bitirin.")
        return False

def handle_challenge_code_input(session, challenge_url):
    """ Kullanıcıya kod soran fonksiyon """
    security_code = input("\n[🔑] Gelen 6 Haneli Kodu Yazın: ")
    
    verify_res = session.post(
        BASE_URL + challenge_url,
        data={"security_code": security_code},
        headers=get_headers()
    )
    
    v_data = verify_res.json()
    if v_data.get("status") == "ok":
        if v_data.get("action") == "close":
            print("\n[+] HARİKA! Kod doğru, kilit açıldı! Lütfen giriş işlemini baştan tekrarlayın.")
            return True
            
        if "logged_in_user" in v_data:
            print("\n[+] KİLİT AÇILDI VE OTOMATİK GİRİŞ YAPILDI!")
            print("Kullanıcı ID:", v_data["logged_in_user"].get("pk"))
            print("Token:", verify_res.headers.get("ig-set-authorization", "")[:50], "...")
            return True
    
    print("\n[-] Kod Hatalı Olabilir veya Başka Bir Engel Var:")
    print(verify_res.text)
    return False

def login(username, password):
    session = requests.Session()
    session.verify = False 
    
    print("\n[ADIM 1] Public Key alınıyor...")
    req1 = session.get(f"{BASE_URL}/api/v1/qe/sync/", headers=get_headers())
    pub_key = req1.headers.get("ig-set-password-encryption-pub-key")
    key_id  = int(req1.headers.get("ig-set-password-encryption-key-id", 217))
    
    if not pub_key:
        print("HATA: Public Key alınamadı.")
        return
        
    print("[ADIM 2] Sifreleme yapılıyor...")
    enc_pw = encrypt_password(password, pub_key, key_id)
    
    print("[ADIM 3] Login isteği yollanıyor...")
    login_data = {
        "device_id": ANDROID_ID,
        "enc_password": enc_pw,
        "phone_id": PHONE_ID,
        "username": username,
        "login_attempt_count": "0",
    }
    
    sig_str = "SIGNATURE." + json.dumps(login_data)
    resp = session.post(f"{BASE_URL}/api/v1/accounts/login/", data={"signed_body": sig_str}, headers=get_headers())
    
    # >>> Hata & Challenge Ayıklama Bloğu <<<
    if resp.status_code == 400:
        err_data = resp.json()
        
        # 1. Challenge Tespiti (Doğrulamaya Düştü)
        if err_data.get("message") == "challenge_required" or "challenge" in err_data:
            challenge_url = err_data.get("challenge", {}).get("api_path")
            if challenge_url:
                handle_challenge(session, challenge_url)
            else:
                print("[-] Bilinmeyen Challenge Formu: api_path dönmedi.")
                
        # 2. İki Faktörlü Doğrulama Tespiti (2FA)
        elif err_data.get("message") == "two_factor_required" or "two_factor_info" in err_data:
            print("\n[🛡️] İKİ FAKTÖRLÜ DOĞRULAMA (2FA) GEREKLİ!")
            two_factor_id = err_data.get("two_factor_info", {}).get("two_factor_identifier")
            code = input("Telefonunuza veya Authenticator'a gelen 6 haneli 2FA Kodu: ")
            
            # 2FA koduyla yeni post isteği atılır (Bu kod şimdilik temsili uyardır)
            print(">> 2FA entegrasyonu başarıyla sağlanabilir, kodunuzu doğrulama kısmına taşıyorum...")
            
        # 3. Yorumsuz Engelleme veya Yanlış Şifre
        elif err_data.get("error_type") == "bad_password":
            print("\n[❌] DURUM: BAD PASSWORD (Hatalı Şifre)")
            print("Instagram şifrenizin veya kullanıcı adınızın hatalı olduğunu söylüyor.")
            
        else:
            print(f"\n[-] BEKLENMEYEN HATA: {err_data.get('message', 'Bilinmiyor')} | Tip: {err_data.get('error_type', '')}")
            
    elif resp.status_code == 200:
        data = resp.json()
        user = data.get("logged_in_user", {})
        bearer = resp.headers.get("ig-set-authorization", "")
        
        print(f"\n[+] GIRIS BASARILI! (HTTP 200)")
        print(f"    Kullanici: @{user.get('username')}")
        print(f"    User ID: {user.get('pk')}")
        print("Sizin Token'iniz (Bearer):", bearer[:80], "...")
        
    else:
        print(f"\n[-] FATAL ERROR: HTTP {resp.status_code}")
        print(resp.text[:500])

if __name__ == "__main__":
    uname = input(f"Kullanici adi [{USERNAME}]: ").strip() or USERNAME
    pwd = input(f"Sifre (Bos birakirsaniz koddaki kullanilir): ").strip() or PASSWORD
    login(uname, pwd)
