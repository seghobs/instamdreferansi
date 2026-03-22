"""
Instagram Hesaplar Merkezi — Login Olmuş Tüm Cihazları Listeleme
=================================================================
mitmweb hesaplar_merkezi/ flow kayıtlarına dayalı.

Endpoint'ler:
  1. login_activities   → tüm login session/cihaz listesi
  2. device_management  → tek cihaz detay bilgisi (opsiyonel)
"""

import base64
import json
import logging
import re
import time
import uuid
from urllib.parse import urlencode, unquote

from curl_cffi import requests as cffi_requests

# ─── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("cihaz_listesi")

# ─── Cihaz Sabitleri (flow'dan) ───────────────────────────────────────────────
DEVICE = {
    "device_id":        "80536d23-8663-4731-bda8-0cdff0ad596d",
    "android_id":       "android-8ea7f988cd1f3355",
    "family_device_id": "c84bd448-07a8-4ae8-8a1b-54a25d24d768",
    "manufacturer":     "Asus",
    "model":            "ASUS_I003DD",
    "device":           "ASUS_I003DD",
    "cpu":              "intel",
    "android_version":  "9",
    "android_api_level":"28",
    "dpi":              "240dpi",
    "resolution":       "720x1280",
    "app_version":      "415.0.0.36.76",
    "version_code":     "874816591",
    "app_id":           "567067343352427",
    "locale":           "tr_TR",
    "language":         "tr-TR",
    "timezone_offset":  "10800",
}

BLOKS_VERSION_ID = "cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d"


def decode_auth_token(token: str) -> dict:
    """Bearer IGT:2:{base64} → ds_user_id + sessionid çıkar."""
    try:
        b64_part = token.split("IGT:2:")[1]
        decoded = base64.b64decode(b64_part + "==").decode()
        return json.loads(unquote(decoded))
    except Exception:
        return {}


def build_headers(auth_token: str, nav_chain: str = None, x_client_endpoint: str = None) -> dict:
    """Flow'dan alınan header seti."""
    d = DEVICE
    ua = (
        f"Instagram {d['app_version']} Android "
        f"({d['android_api_level']}/{d['android_version']}; "
        f"{d['dpi']}; {d['resolution']}; "
        f"{d['manufacturer']}; {d['model']}; {d['device']}; "
        f"{d['cpu']}; {d['locale']}; {d['version_code']})"
    )

    if not nav_chain:
        nav_chain = (
            f"SelfFragment:self_profile:2:main_profile:{time.time():.3f}:::"
            f"{time.time():.3f}"
        )

    headers = {
        # ── Kimlik ──
        "Authorization":          auth_token,
        "X-IG-App-ID":            d["app_id"],
        "X-IG-Device-ID":         d["device_id"],
        "X-IG-Android-ID":        d["android_id"],
        "X-IG-Family-Device-ID":  d["family_device_id"],
        "IG-Intended-User-ID":    decode_auth_token(auth_token).get("ds_user_id", "0"),
        "IG-U-DS-User-ID":        decode_auth_token(auth_token).get("ds_user_id", "0"),

        # ── Bloks ──
        "X-Bloks-Version-ID":                BLOKS_VERSION_ID,
        "X-Bloks-Is-Layout-RTL":             "false",
        "X-Bloks-Prism-Colors-Enabled":      "true",
        "X-Bloks-Prism-Button-Version":      "INDIGO_PRIMARY_BORDERED_SECONDARY",
        "X-Bloks-Prism-Font-Enabled":        "true",
        "X-Bloks-Prism-Extended-Palette-Indigo":           "true",
        "X-Bloks-Prism-Extended-Palette-Red":              "true",
        "X-Bloks-Prism-Extended-Palette-Rest-Of-Colors":   "true",
        "X-Bloks-Prism-Extended-Palette-Polish-Enabled":   "false",
        "X-Bloks-Prism-Extended-Palette-Gray":             "false",
        "X-Bloks-Prism-Indigo-Link-Version":               "1",

        # ── Pigeon ──
        "X-Pigeon-Session-ID":    f"UFS-{uuid.uuid4()}-0",
        "X-Pigeon-Rawclienttime": f"{time.time():.3f}",

        # ── Locale / Cihaz ──
        "X-IG-App-Locale":        d["locale"],
        "X-IG-Device-Locale":     d["locale"],
        "X-IG-Mapped-Locale":     d["locale"],
        "X-IG-Timezone-Offset":   d["timezone_offset"],
        "X-IG-Capabilities":      "3brTv10=",
        "X-IG-Connection-Type":   "WIFI",
        "X-IG-Device-Languages":  json.dumps({"system_languages": d["language"]}),

        # ── Network ──
        "X-FB-Connection-Type":    "WIFI",
        "X-FB-Network-Properties": "Wifi;Validated;",
        "X-FB-Client-IP":          "True",
        "X-FB-Server-Cluster":     "True",
        "X-FB-HTTP-Engine":        "Tigon/MNS/TCP",

        # ── Standart ──
        "Accept-Language":   f"{d['language']}, en-US",
        "Accept-Encoding":   "zstd",
        "User-Agent":        ua,
        "Content-Type":      "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Tigon-Is-Retry":  "False",
    }

    if x_client_endpoint:
        headers["X-IG-Client-Endpoint"] = x_client_endpoint
    if nav_chain:
        headers["X-IG-Nav-Chain"] = nav_chain

    return headers


class HesaplarMerkezi:
    BASE = "https://i.instagram.com"

    def __init__(self, auth_token: str):
        self.auth_token = auth_token
        self.token_info = decode_auth_token(auth_token)
        self.user_id = self.token_info.get("ds_user_id", "0")
        self.http = cffi_requests.Session(impersonate="safari153")
        self.nav_step = 0

    def _nav_chain(self, frag: str = "SelfFragment:self_profile") -> str:
        self.nav_step += 1
        ts = time.time()
        return f"{frag}:{self.nav_step}:main_profile:{ts:.3f}:::{ts:.3f}"

    def _post(self, url: str, params: dict, headers: dict) -> dict:
        body = urlencode(params)
        log.debug("POST %s (%d bytes)", url, len(body))
        r = self.http.post(url, headers=headers, data=body, timeout=30)
        r.raise_for_status()
        try:
            return r.json()
        except Exception:
            return {"_raw": r.text[:5000]}

    # ── ADIM 1: Login Aktiviteleri ──────────────────────────────────────────

    def get_login_activities(self, profile_identifier: str = None) -> dict:
        """
        POST /api/v1/bloks/apps/com.bloks.www.fx.settings.security.login_activities/
        Tüm login yapılmış cihaz/session listesini getirir.
        """
        log.info("[+] Login aktiviteleri cekiliyor...")

        url = f"{self.BASE}/api/v1/bloks/apps/com.bloks.www.fx.settings.security.login_activities/"

        if not profile_identifier:
            # Flow'daki default profile_identifier formatı
            profile_identifier = (
                "FXACINFRAOBIDPERVIEWERAVPT_s_"
                "5Giyul544l2z071GBpZae56EIZgher56zH4npUMreGMxrA48bsq5jUa8TJtCsagohf2Nf3"
                "-xw1zM7FjdY87g"
            )

        params = {
            "params": json.dumps({
                "client_input_params": {
                    "profile_identifier": profile_identifier,
                    "account_type": 1,
                },
                "server_params": {
                    "is_device_management": 1,
                    "INTERNAL_INFRA_screen_id": "login_activities",
                }
            }),
            "_uuid": DEVICE["device_id"],
            "bk_client_context": json.dumps({
                "bloks_version": BLOKS_VERSION_ID,
                "styles_id": "instagram",
                "theme_params": [{"value": ["three_neutral_gray"], "design_system_name": "XMDS"}],
            }),
            "bloks_versioning_id": BLOKS_VERSION_ID,
        }

        headers = build_headers(
            self.auth_token,
            nav_chain=self._nav_chain(),
            x_client_endpoint="IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities",
        )

        resp = self._post(url, params, headers)
        return resp

    # ── ADIM 2: Cihaz Detayları ─────────────────────────────────────────────

    def get_device_management(self, account_id: str = None, session_id: str = None) -> dict:
        """
        POST /api/v1/bloks/apps/com.bloks.www.fx.settings.device_management/
        Belirli bir cihazın detaylı bilgisini getirir.
        """
        log.info("[+] Cihaz detaylari cekiliyor...")

        url = f"{self.BASE}/api/v1/bloks/apps/com.bloks.www.fx.settings.device_management/"

        if not account_id:
            account_id = "17841433300670636"  # Flow'dan

        params = {
            "params": json.dumps({
                "client_input_params": {
                    "device_name": DEVICE["model"],
                    "family_device_id": DEVICE["family_device_id"],
                    "session_id": session_id or f"{self.user_id}:{int(time.time())}",
                },
                "server_params": {
                    "account_type": 1,
                    "account_id": account_id,
                    "is_active": 1,
                    "INTERNAL_INFRA_screen_id": "DEVICE_DETAILS",
                }
            }),
            "_uuid": DEVICE["device_id"],
            "bk_client_context": json.dumps({
                "bloks_version": BLOKS_VERSION_ID,
                "styles_id": "instagram",
                "theme_params": [{"value": ["three_neutral_gray"], "design_system_name": "XMDS"}],
            }),
            "bloks_versioning_id": BLOKS_VERSION_ID,
        }

        headers = build_headers(
            self.auth_token,
            nav_chain=self._nav_chain(),
            x_client_endpoint="IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management",
        )

        resp = self._post(url, params, headers)
        return resp

    # ── ADIM 3: Logout Session (opsiyonel) ──────────────────────────────────

    def logout_session(self, session_id: str, account_id: str = None) -> dict:
        """
        POST /api/v1/bloks/async_action/com.bloks.www.fx.settings.security.logout_session/
        Belirli bir cihazın oturumunu kapatır.
        """
        log.info("[-] Oturum kapatiliyor: %s", session_id)

        url = f"{self.BASE}/api/v1/bloks/async_action/com.bloks.www.fx.settings.security.logout_session/"

        if not account_id:
            account_id = 17841433300670636

        params = {
            "params": json.dumps({
                "client_input_params": {
                    "session_ids": [session_id],
                    "family_device_id": DEVICE["family_device_id"],
                    "logout_all": 0,
                },
                "server_params": {
                    "account_type": 1,
                    "INTERNAL__latency_qpl_marker_id": 36707139,
                    "account_id": account_id,
                    "expand_sessions_on_fdid": 1,
                }
            }),
            "_uuid": DEVICE["device_id"],
            "bk_client_context": json.dumps({
                "bloks_version": BLOKS_VERSION_ID,
                "styles_id": "instagram",
                "theme_params": [{"value": ["three_neutral_gray"], "design_system_name": "XMDS"}],
            }),
            "bloks_versioning_id": BLOKS_VERSION_ID,
        }

        headers = build_headers(
            self.auth_token,
            nav_chain=self._nav_chain(),
            x_client_endpoint="IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management",
        )

        resp = self._post(url, params, headers)
        return resp


# ─── Bloks Response Parser ─────────────────────────────────────────────────────

def parse_devices_from_bloks(response: dict) -> list:
    """
    Bloks response'undan cihaz bilgilerini çıkarır.
    Bloks tree formatında cihaz isimleri, session ID'ler, tarihler vb.
    unicode-escaped string'ler olarak saklanır.
    """
    devices = []
    resp_text = json.dumps(response, ensure_ascii=False)

    # Cihaz isimlerini bul (Türkçe karakterler dahil)
    # Bloks response'unda cihaz isimleri "Asus ROG Phone 3 Strix" gibi görünür
    device_name_patterns = [
        # "cihaz_adi" formatında
        r'"((?:Asus|Samsung|iPhone|Huawei|Xiaomi|Redmi|OPPO|Vivo|OnePlus|Google|LG|Sony|'
        r'HONOR|Honor|Realme|POCO|Nokia|Motorola|Tecno|Infinix|General Mobile|Casper)[^"]{0,80})"',
    ]

    found_names = set()
    for pattern in device_name_patterns:
        matches = re.findall(pattern, resp_text, re.IGNORECASE)
        for m in matches:
            clean = m.strip()
            if len(clean) > 3 and clean not in found_names:
                found_names.add(clean)

    # Session ID formatlarını bul (örn: "20:1774193348")
    session_pattern = r'"(\d+:\d{10,})"'
    sessions = list(set(re.findall(session_pattern, resp_text)))

    # Family device ID'leri bul (UUID formatında)
    uuid_pattern = r'"([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})"'
    uuids = list(set(re.findall(uuid_pattern, resp_text)))

    # Timestamp'leri bul ve tarihe çevir
    ts_pattern = r'"((?:17\d{8}|16\d{8})\d*)"'
    raw_timestamps = re.findall(ts_pattern, resp_text)
    timestamps = []
    for ts in raw_timestamps:
        try:
            ts_int = int(ts)
            if 1600000000 < ts_int < 1800000000:
                from datetime import datetime
                dt = datetime.fromtimestamp(ts_int)
                timestamps.append({"raw": ts, "date": dt.strftime("%Y-%m-%d %H:%M:%S")})
        except (ValueError, OSError):
            pass

    # Account ID'leri bul
    account_pattern = r'"account_id"\s*[,:]\s*"?(\d{10,})"?'
    account_ids = list(set(re.findall(account_pattern, resp_text)))

    # "is_active" bilgisini bul
    active_pattern = r'"is_active"\s*[,:]\s*(true|false)'
    active_states = re.findall(active_pattern, resp_text, re.IGNORECASE)

    # Cihaz bilgilerini birleştir
    device_list = list(found_names)

    if device_list:
        for i, name in enumerate(device_list):
            device_info = {
                "device_name": name,
                "session_id": sessions[i] if i < len(sessions) else "N/A",
                "device_uuid": uuids[i] if i < len(uuids) else "N/A",
                "is_active": active_states[i] if i < len(active_states) else "N/A",
            }
            devices.append(device_info)
    else:
        # Cihaz ismi bulunamazsa ham verileri döndür
        log.warning("Cihaz ismi bulunamadı, ham veriler gösteriliyor")
        devices.append({
            "sessions_found": sessions[:20],
            "uuids_found": uuids[:20],
            "account_ids": account_ids,
            "timestamps": timestamps[:10],
        })

    return devices


def parse_devices_from_device_mgmt(response: dict) -> list:
    """
    device_management response'undan cihaz detaylarını çıkarır.
    """
    devices = []
    resp_text = json.dumps(response, ensure_ascii=False)

    # Bloks payload'daki cihaz listesi
    # "device_name" → cihaz adı
    # "last_activity" → son aktivite zamanı
    # "login_time" → login zamanı
    # "is_active" → aktif mi

    # Bloks tree'de cihaz adları dhv("...") fonksiyonunda görünür
    dhv_pattern = r'dhv\s*\(\s*"([^"]+)"\s*\)'
    dhv_matches = re.findall(dhv_pattern, resp_text)

    # Unicode decode
    decoded_names = []
    for name in dhv_matches:
        try:
            decoded = name.encode().decode('unicode_escape')
            decoded_names.append(decoded)
        except Exception:
            decoded_names.append(name)

    # Timestamp'ler
    ts_pattern = r'(\d{10})\d*'
    ts_matches = re.findall(ts_pattern, resp_text)

    from datetime import datetime
    for i, name in enumerate(decoded_names):
        login_time = "N/A"
        if i < len(ts_matches):
            try:
                ts = int(ts_matches[i])
                if 1600000000 < ts < 1800000000:
                    login_time = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
            except (ValueError, OSError):
                pass

        devices.append({
            "device_name": name,
            "login_time": login_time,
        })

    return devices


# ─── Ana Program ───────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("  Instagram Hesaplar Merkezi — Cihaz Listesi")
    print("=" * 60)
    print()

    # Authorization token al
    auth_token = input("Authorization token (Bearer IGT:2:...): ").strip()
    if not auth_token.startswith("Bearer "):
        auth_token = "Bearer " + auth_token

    token_info = decode_auth_token(auth_token)
    user_id = token_info.get("ds_user_id", "?")
    print(f"\n[+] User ID: {user_id}")
    print()

    client = HesaplarMerkezi(auth_token)

    # ── Login Aktiviteleri ──────────────────────────────────────────────
    try:
        resp = client.get_login_activities()
    except Exception as e:
        log.error("login_activities hatası: %s", e)
        return

    # Response'u dosyaya kaydet
    with open("login_activities_response.json", "w", encoding="utf-8") as f:
        json.dump(resp, f, ensure_ascii=False, indent=2)
    log.info("[-] Response kaydedildi: login_activities_response.json")

    # Cihazları parse et
    devices = parse_devices_from_bloks(resp)

    print("\n" + "=" * 60)
    print("  BULUNAN CIHAZLAR / SESSION'LAR")
    print("=" * 60 + "\n")

    if devices and "sessions_found" in devices[0]:
        # Ham veri modu
        d = devices[0]
        print("Cihaz ismi çıkarılamadı. Ham veriler:")
        print(f"\n  Session ID'ler ({len(d['sessions_found'])}):")
        for s in d["sessions_found"]:
            print(f"    • {s}")
        print(f"\n  UUID'ler ({len(d['uuids_found'])}):")
        for u in d["uuids_found"]:
            print(f"    • {u}")
        print(f"\n  Account ID'ler:")
        for a in d["account_ids"]:
            print(f"    • {a}")
        print(f"\n  Timestamp'ler:")
        for t in d["timestamps"]:
            print(f"    • {t['date']} ({t['raw']})")
    else:
        for i, d in enumerate(devices, 1):
            active_icon = "[+] " if str(d.get("is_active")).lower() == "true" else "[-] "
            print(f"  {i}. {active_icon} {d.get('device_name', 'Bilinmeyen')}")
            if d.get("session_id") != "N/A":
                print(f"     Session ID : {d['session_id']}")
            if d.get("device_uuid") != "N/A":
                print(f"     UUID       : {d['device_uuid']}")
            print()

    # ── Device Management (opsiyonel) ───────────────────────────────────
    print("-" * 60)
    show_detail = input("\nCihaz detaylarını çekmek ister misin? (e/h): ").strip().lower()
    if show_detail == "e":
        try:
            resp2 = client.get_device_management()
            with open("device_management_response.json", "w", encoding="utf-8") as f:
                json.dump(resp2, f, ensure_ascii=False, indent=2)
            log.info("[-] Response kaydedildi: device_management_response.json")

            detail_devices = parse_devices_from_device_mgmt(resp2)
            print("\n" + "=" * 60)
            print("  CIHAZ DETAYLARI")
            print("=" * 60 + "\n")
            for i, d in enumerate(detail_devices, 1):
                print(f"  {i}. {d.get('device_name', 'Bilinmeyen')}")
                print(f"     Login Tarihi: {d.get('login_time', 'N/A')}")
                print()
        except Exception as e:
            log.error("device_management hatası: %s", e)

    print("=" * 60)
    print("  [OK] Islem tamamlandi")
    print("=" * 60)


if __name__ == "__main__":
    main()
