# Instagram Hesaplar Merkezi — API Flow & Cihaz Listeleme

Bu proje, Instagram Android uygulamasının **Hesaplar Merkezi (Accounts Center)** bölümündeki API isteklerini analiz ederek login yapılmış tüm cihazları listeleyen bir Python script'idir. `mitmweb` ile yakalanmış gerçek Instagram uygulama trafiğine dayanmaktadır.

---

## Dosya Yapısı

```
instagram_login_flow/
├── ig_login.py                    # Instagram login akışı (orijinal)
├── cihaz_listesi.py               # Hesaplar Merkezi cihaz listeleme script'i
├── INSTAGRAM_API_README (3).md    # Instagram API tam referans dokümanı
└── hesaplar_merkezi/              # mitmweb ile yakalanmış HTTP traffic kayıtları
    ├── 1.txt                      # navigation.log (login_activities navigasyonu)
    ├── 2.txt                      # navigation.log (login_activities ekran görüntüleme)
    ├── 3.txt                      # login_activities bloks/apps (cihaz listesi)
    ├── 4.txt                      # navigation.log (setting_account_view)
    ├── 5.txt                      # meta_security_checkup.write_status
    ├── 6.txt                      # device_management bloks/apps (cihaz detayları)
    ├── 7.txt                      # logout_session (oturum kapatma)
    ├── 8.txt                      # navigation.log (login_activities dönüş)
    ├── 9.txt                      # meta_security_checkup.write_status
    └── 10.txt                     # /rmd (Remote Module Download)
```

---

## Keşfedilen Endpoint'ler

### 1. Login Aktiviteleri (Cihaz Listesi)

```
POST https://i.instagram.com/api/v1/bloks/apps/com.bloks.www.fx.settings.security.login_activities/
```

Tüm login yapılmış cihaz ve oturum bilgilerini getirir. Response boyutu ~600KB'dir.

**Endpoint Türü:** `bloks/apps` (sorgu tipi, layout döndürür)

**Özel Header'lar:**

```http
X-FB-Friendly-Name: IgApi: bloks/apps/com.bloks.www.fx.settings.security.login_activities/
X-IG-Client-Endpoint: IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities
X-IG-Nav-Chain: SelfFragment:self_profile:2:main_profile:1774193783.159:::1774193783.159,...,
                IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities:8:button:1774193808.677:::1774193808.677
X-IG-Salt-IDs: 332016044,332020615
X-IG-Is-Foldable: false
X-FB-Request-Analytics-Tags: {"network_tags":{"product":"567067343352427","surface":"undefined","request_category":"api","purpose":"fetch","retry_attempt":"0"}}
X-IG-Bandwidth-Speed-Kbps: 6719.000
X-IG-Bandwidth-TotalBytes-B: 0
X-IG-Bandwidth-TotalTime-Ms: 0
X-FB-AppNetSession-Nid: {session_id},Wifi
X-FB-AppNetSession-Sid: {connection_uuid}
X-FB-Conn-UUID-Client: {client_uuid}
X-Mid: aYSq_wABAAHzJloB7ukV9TUJcr4k
X-IG-WWW-Claim: hmac.AR1Nwyi2WIzkN3Dinyhe1yA6idHk-IYSd3Fs4cKM6cVpgHzz
X-Meta-USDID: {device_attestation_token}
X-Meta-ZCA: {device_integrity_payload}
X-FB-RMD: state=URL_ELIGIBLE
```

**Request Body (tam):**

```
params=%7B%22client_input_params%22%3A%7B%22profile_identifier%22%3A%22FXACINFRAOBIDPERVIEWERAVPT_s_5Giyul544l2z071GBpZae56EIZgher56zH4npUMreGMxrA48bsq5jUa8TJtCsagohf2Nf3-xw1zM7FjdY87g%22%2C%22account_type%22%3A1%7D%2C%22server_params%22%3A%7B%22is_device_management%22%3A1%2C%22INTERNAL_INFRA_screen_id%22%3A%22login_activities%22%7D%7D
&_uuid=80536d23-8663-4731-bda8-0cdff0ad596d
&bk_client_context=%7B%22bloks_version%22%3A%22cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d%22%2C%22styles_id%22%3A%22instagram%22%2C%22theme_params%22%3A%5B%7B%22value%22%3A%5B%22three_neutral_gray%22%5D%2C%22design_system_name%22%3A%22XMDS%22%7D%5D%7D
&bloks_versioning_id=cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d
```

**Response Headers (önemli):**

```http
HTTP/2.0 200
content-type: application/json; charset=utf-8
x-stack: distillery
x-ig-origin-region: cln
x-ig-push-state: experimental
x-ig-request-elapsed-time-ms: 2468
content-length: 604912

ig-set-ig-u-rur: CLN,33205094022,1805729814:01fe93c83d...
ig-set-ig-u-ds-user-id: 33205094022
ig-set-ig-u-ig-direct-region-hint:
ig-set-ig-u-shbid:
ig-set-ig-u-shbts:
```

**Response (ham):**

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1z4rcsmzym": "\t(e2a (euh (fme ... \"family_device_id\")) 0) (dzw (fom 13784 38 (fom 13901 35 ... \"com.bloks.www.fx.settings.device_management\" 49 719983200 45 \"DEVICE_DETAILS\" 46 0 42 (dkc (fom 15932 36 \"none\" 40 (dnk \"...\"))) 56 (e24 (f6m 6))) ... (f6m 6 \"params\" (fma (f4i (dkc \"server_params\" \"client_input_params\") (dkc (f4i (dkc \"account_id\" \"account_type\" \"is_active\" \"INTERNAL_INFRA_screen_id\") (dkc \"17841433300670636\" 1 true \"DEVICE_DETAILS\")) (f4i (dkc \"device_name\" \"family_device_id\" \"session_id\") (dkc (f4g (dk8 (dnt \"...\"))) ...))))"
      },
      "data": [
        {"id": "1z4rcsmzyn", "type": "gs", "data": {"key": "CAA_LOGIN_FALLBACK:fallback_triggered", "mode": "d", "initial": false}}
      ],
      "props": [
        {"id": "-2676773183428017521", "name": "ttrc_instance_id"}
      ]
    }
  },
  "status": "ok"
}
```

---

### 2. Cihaz Yönetimi (Detay Bilgi)

```
POST https://i.instagram.com/api/v1/bloks/apps/com.bloks.www.fx.settings.device_management/
```

Belirli bir cihazın detaylı bilgisini getirir. Response boyutu ~72KB'dir.

**Endpoint Türü:** `bloks/apps`

**Özel Header'lar:**

```http
X-FB-Friendly-Name: IgApi: bloks/apps/com.bloks.www.fx.settings.device_management/
X-IG-Client-Endpoint: IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management
X-IG-Nav-Chain: ...:IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management:9:button:1774194292.807:::1774194292.807
X-Network-Signal: 02:00:00:00:01:00
```

**Request Body (tam):**

```
params=%7B%22client_input_params%22%3A%7B%22device_name%22%3A%22Asus+ROG+Phone+3+Strix%22%2C%22family_device_id%22%3A%22661C8B1F-7F8B-458F-9AF5-1A7385EB4674%22%2C%22session_id%22%3A%2220%3A1774193348%22%7D%2C%22server_params%22%3A%7B%22account_type%22%3A1%2C%22account_id%22%3A%2217841433300670636%22%2C%22is_active%22%3A0%2C%22INTERNAL_INFRA_screen_id%22%3A%22DEVICE_DETAILS%22%7D%7D
&_uuid=80536d23-8663-4731-bda8-0cdff0ad596d
&bk_client_context=...
&bloks_versioning_id=cde38ed...
```

**Response Headers:**

```http
HTTP/2.0 200
content-length: 72350
x-ig-request-elapsed-time-ms: 323
x-stack: distillery
ig-set-ig-u-rur: CLN,33205094022,1805730296:01fea4cac...
```

**Response (ham, truncated):**

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1zqzn692go": "\t(dnh \"1zqzn6927d\" (f6m 6))",
        "1zqzn692gp": "\t(e2f (e1w (dnk \"1zqzn692gq\") 36707139 202413860300134 \"com.bloks.www.fx.settings.navigation.log\" (f4i (dkc \"event\" \"node_id\" \"screen_id\") (dkc \"setting_back_button\" \"password_change\" \"fx.settings.security.change_password\")) ...)",
        "1zqzn692gq": "\t(e2f (fh0 (e25 0) (e25 1) (fom 13704)) ... \"com.bloks.www.fx.settings.security.logout_session\" ...)",
        "1zqzn692h7": "\t(e2f (e1w (dnk \"1zqzn692gq\") 36707139 202413860300206 \"com.bloks.www.fx.settings.security.logout_session\" (f4i (dkc \"account_id\" \"account_type\" ...))"
      }
    }
  },
  "status": "ok"
}
```

---

### 3. Oturum Kapatma (Logout)

```
POST https://i.instagram.com/api/v1/bloks/async_action/com.bloks.www.fx.settings.security.logout_session/
```

Belirli bir cihazın oturumunu kapatır. Şüpheli cihaz durumunda Instagram engelleyebilir.

**Endpoint Türü:** `bloks/async_action` (aksiyon tipi, sonuç döndürür)

**Özel Header'lar:**

```http
X-FB-Friendly-Name: IgApi: bloks/async_action/com.bloks.www.fx.settings.security.logout_session/
X-IG-Client-Endpoint: IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management
X-Network-Signal: 02:00:00:00:01:00
```

**Request Body (tam):**

```
params=%7B%22client_input_params%22%3A%7B%22session_ids%22%3A%5B%2220%3A1774193348%22%5D%2C%22family_device_id%22%3A%22c84bd448-07a8-4ae8-8a1b-54a25d24d768%22%2C%22logout_all%22%3A0%7D%2C%22server_params%22%3A%7B%22account_type%22%3A1%2C%22INTERNAL__latency_qpl_marker_id%22%3A36707139%2C%22account_id%22%3A17841433300670636%2C%22expand_sessions_on_fdid%22%3A1%2C%22requested_screen_component_type%22%3Anull%2C%22machine_id%22%3Anull%2C%22INTERNAL__latency_qpl_instance_id%22%3A202413860300206%7D%7D
&_uuid=80536d23-8663-4731-bda8-0cdff0ad596d
&bk_client_context=...
&bloks_versioning_id=cde38ed...
```

**Response Headers:**

```http
HTTP/2.0 200
content-length: 1189
x-ig-request-elapsed-time-ms: 2790
ig-set-ig-u-rur: CLN,33205094022,1805730319:01fe5cdb91b...
```

**Response (başarılı):**

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1zrymrwwi3": "\t(e1w (e24 (dzj null (e25 0))) (e25 1))"
      },
      "data": [],
      "props": [{"id": "5948665111917043230", "name": "ttrc_instance_id"}],
      "action": "\t(e1w (e24 (e2f (e3z (fom 13799 40 \"Bu degisikligi su anda yapamazsin\" 35 \"Cunku genellikle kullanmadigin bir cihazi kullandigini fark ettik ve hesabini guvende tutmamiz gerekiyor.\\n\\nBu cihazi bir sure kullandiktan sonra bu degisikligi yapmana izin verecegiz.\" 36 (fom 13800 36 \"Tamam\" 35 (dnk \"1zrymrwwi3\"))) ...))"
    }
  },
  "status": "ok"
}
```

**Engelleme mesajı (tr):**

> *"Bu degisikligi su anda yapamazsin. Cunku genellikle kullanmadigin bir cihazi kullandigini fark ettik ve hesabini guvende tutmamiz gerekiyor. Bu cihazi bir sure kullandiktan sonra bu degisikligi yapmana izin verecegiz."*

**Engelleme mesajı (en):**

> *"You can't make this change right now. We noticed you're using a device you don't usually use, and we need to keep your account safe."*

---

### 4. Meta Security Checkup

```
POST https://i.instagram.com/api/v1/bloks/async_action/com.bloks.www.fx.settings.meta_security_checkup.write_status/
```

Hesap güvenlik durumu kaydı. Genellikle navigation log ile birlikte gönderilir.

**Endpoint Türü:** `bloks/async_action`

**Özel Header'lar:**

```http
X-FB-Friendly-Name: IgApi: bloks/async_action/com.bloks.www.fx.settings.meta_security_checkup.write_status/
X-IG-Client-Endpoint: IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities
```

**Request Body:**

```
params=%7B%22client_input_params%22%3A%7B%7D%2C%22server_params%22%3A%7B%22requested_screen_component_type%22%3Anull%2C%22wyli_last_review_time%22%3A1774193812%2C%22machine_id%22%3Anull%2C%22INTERNAL__latency_qpl_marker_id%22%3A36707139%2C%22INTERNAL__latency_qpl_instance_id%22%3A200671806900000%7D%7D
```

**Response Headers:**

```http
HTTP/2.0 200
content-length: 550
x-ig-request-elapsed-time-ms: 56
```

**Response:**

```json
{
  "layout": {
    "bloks_payload": {
      "data": [],
      "props": [{"id": "4153815496678452984", "name": "ttrc_instance_id"}],
      "action": "\t(e53, 1)"
    }
  },
  "status": "ok"
}
```

---

### 5. Navigation Log

```
POST https://i.instagram.com/api/v1/bloks/async_action/com.bloks.www.fx.settings.navigation.log/
```

Kullanıcı navigasyon takibi. Her ekran geçişinde gönderilir.

**Endpoint Türü:** `bloks/async_action`

**Özel Header'lar:**

```http
X-FB-Friendly-Name: IgApi: bloks/async_action/com.bloks.www.fx.settings.navigation.log/
X-IG-Client-Endpoint: IgCdsScreenNavigationLoggerModule:com.bloks.www.fxcal.settings.navigation.sq
X-IG-Nav-Chain: SelfFragment:self_profile:2:main_profile:1774193783.159:::1774193783.159,ProfileMediaTabFragment:self_profile:3:button:1774193783.245:::1774193783.245,SettingsScreenFragment:main_settings_screen:4:button:1774193786.78:::1774193786.78,com.bloks.www.fxcal.settings.FXAccountsCenterHomeScreenQuery:com.bloks.www.fxcal.settings.FXAccountsCenterHomeScreenQuery:5:button:1774193788.592:::1774193788.592,IgCdsScreenNavigationLoggerModule:com.bloks.www.fxcal.settings.navigation.sq:6:button:1774193796.447:::1774193796.447
```

**`event` parametreleri:**

| Event | Açıklama |
|-------|----------|
| `setting_navigate` | Ayarlara giriş / Ekranlar arası geçiş |
| `setting_view` | Ekran görüntüleme |
| `setting_account_view` | Hesap bilgisi görüntüleme |
| `setting_back_button` | Geri butonu basıldı |

**`node_id` değerleri:**

| node_id | Ekran |
|---------|-------|
| `login_activities` | Giriş Aktiviteleri |
| `password_change` | Şifre Değiştirme |
| `security_center` | Güvenlik Merkezi |

**Request Body (tam, 1.txt'den):**

```
params=%7B%22client_input_params%22%3A%7B%22session_id%22%3A%220c7ff6e4-0510-42f8-84d4-205264da86bc%22%7D%2C%22server_params%22%3A%7B%22INTERNAL__latency_qpl_marker_id%22%3A36707139%2C%22INTERNAL__latency_qpl_instance_id%22%3A200628730200017%2C%22event%22%3A%22setting_navigate%22%2C%22entrypoint%22%3A%22app_settings%22%2C%22node_id%22%3A%22login_activities%22%7D%7D
```

**Response:**

```json
{
  "layout": {
    "bloks_payload": {
      "data": [],
      "props": [{"id": "-2676773183428017521", "name": "ttrc_instance_id"}],
      "action": "\t(e53, 1)"
    }
  },
  "status": "ok"
}
```

---

### 6. RMD (Remote Module Download)

```
POST https://i.instagram.com/rmd?access_token=567067343352427%7Cf249176f09e26ce54212b472dbab8fa8&rule_context=instagram_prod&net_iface=Unknown&reason=TIMER_EXPIRED&prev_token={token}
```

Bot tespiti modüllerini indirir. Bu endpoint diğerlerinden farklı olarak `i.instagram.com/rmd` yolunu kullanır (api/v1 altında değildir).

**Endpoint Türü:** `rmd` (meta-verification module)

**Özel Header'lar:**

```http
X-FB-Friendly-Name: rmd-mapfetcher
X-IG-App-ID: 567067343352427
X-FB-Request-Analytics-Tags: {"network_tags":{"product":"567067343352427","purpose":"none","retry_attempt":"0"},"application_tags":"rmd"}
```

**NOT:** Bu endpoint `Authorization` header'ı gerektirmez. Token query parametresi olarak gönderilir.

**Response:**

```json
{
  "version": 1,
  "cat_param": "_nc_cat",
  "rules": [],
  "hints": {},
  "token": "6fea11ddab8294880f01c7d383d14396",
  "timestamp": 1774194327,
  "tgt_ip": "31.223.3.110",
  "net_iface": "Unknown",
  "reason": "TIMER_EXPIRED",
  "status": "ok"
}
```

**Response Headers (farklı, www stack):**

```http
HTTP/2.0 200
x-stack: www
x-fb-debug: AYweAG7cXOyEx7g+2k0L+3Wd1tCuQ+WcuRLBgB4v7AVXr...
content-length: 208
```

---

## Dinamik Header Değerleri

Her request'te değişen header değerleri:

### X-IG-Nav-Chain

Navigasyon zinciri. Her yeni ekranda son elemanı güncellenir.

**Format:**
```
FragmentClass:screen_name:step_index:event_type:timestamp:::timestamp
```

**Örnek (6 ekran navigasyonu):**
```
SelfFragment:self_profile:2:main_profile:1774193783.159:::1774193783.159,
ProfileMediaTabFragment:self_profile:3:button:1774193783.245:::1774193783.245,
SettingsScreenFragment:main_settings_screen:4:button:1774193786.78:::1774193786.78,
com.bloks.www.fxcal.settings.FXAccountsCenterHomeScreenQuery:com.bloks.www.fxcal.settings.FXAccountsCenterHomeScreenQuery:5:button:1774193788.592:::1774193788.592,
IgCdsScreenNavigationLoggerModule:com.bloks.www.fxcal.settings.navigation.sq:6:button:1774193796.447:::1774193796.447,
IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities.identity_selection:7:button:1774193804.816:::1774193804.816,
IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities:8:button:1774193808.677:::1774193808.677
```

**Fragment Sınıfları:**

| Fragment | Ekran |
|----------|-------|
| `SelfFragment` | Profil sayfası |
| `ProfileMediaTabFragment` | Profil medya sekmesi |
| `SettingsScreenFragment` | Ayarlar ekranı |
| `com.bloks.www.fxcal.settings.FXAccountsCenterHomeScreenQuery` | Hesaplar Merkezi ana sayfa |
| `IgCdsScreenNavigationLoggerModule` | Navigasyon logger (her Bloks ekranı) |

### X-Mid (Machine ID)

Her request'te `ig-set-x-mid` response header'ı ile güncellenir:

```
Request:  X-Mid: aYSq_wABAAHzJloB7ukV9TUJcr4k
Response: ig-set-x-mid: ab_CgAABAAE5NMHLVyKY2ou8VfEz
```

### IG-U-RUR (Request Unique Response)

Her response'ta güncellenir. Format:
```
CLN,{user_id},{timestamp}:{hash}
```

Örnek:
```
CLN,33205094022,1805729801:01fe8674d29e7b100fe4d73778ca835f9d1aa586743e1c11cb92ccdb29136649ab900f3a
CLN,33205094022,1805729808:01fe8b50bad8853f51faee276a6dcc50c0f0f375c4b574737fba97c4afcc43f3c3103fd8
CLN,33205094022,1805729814:01fe93c83d5b9e105544b0d520c5a3a73e4fca686ac540e7f4b377701d304473dbd0f7c9
```

### X-IG-Client-Endpoint

Her endpoint için farklı değer:

| Endpoint | Client Endpoint |
|----------|----------------|
| navigation.log | `IgCdsScreenNavigationLoggerModule:com.bloks.www.fxcal.settings.navigation.sq` |
| login_activities | `IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities` |
| device_management | `IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.device_management` |
| identity_selection | `IgCdsScreenNavigationLoggerModule:com.bloks.www.fx.settings.security.login_activities.identity_selection` |

### X-Meta-USDID (Device Attestation)

```
c65b79b4-6b65-4106-92e1-df65f35f9447.1774197384.MEUCIQDEm5AmUD4kP9Rut_BodDsDZq0dliCw2YMtOA98fbt0VQIgH8iqphwVsA5OWKIJaIeoeXo1rydAUVCIvjiRXg8IoIg
```

Format: `{uuid}.{timestamp}.{attestation_signature}`

### X-Meta-ZCA (Device Integrity)

Base64-encoded JSON. Decode edildiğinde:

```json
{
  "android": {
    "aka": {
      "dataToSign": "{\"time\":\"1774193780812\",\"hash\":\"VOWbh9GzXhFUG0xN_3HEq8sSe0ic2oZfDgd8k9aLAw\"}",
      "signedData": "MEYCIQDe_tg5NlmbInn16xxNVD5-2vCJp9Oy4XumAkK2gLHCAwIhALyleHnX8YokdKq-ESpD1ecd9qalgctp4rwIpBsPhpHv",
      "keyHash": "678ecb4d18fd99efe46599ec457288af1af9ddb1edaba660651434441d362c1ee",
      "lastUploadedKeyTimeMs": 1773878415380
    },
    "gpi": {"token": ""},
    "payload": {
      "plugins": {
        "bat": {"sta": "Charging", "lvl": 100},
        "sct": {},
        "adb": {"usb": -1, "adb": -1, "usb_adb": -1}
      }
    }
  }
}
```

### X-Pigeon-Session-ID

```
UFS-{uuid}-0
```

Her oturumda sabit kalır, app yeniden başlatılana kadar değişmez.

### X-Pigeon-Rawclienttime

```
{unix_timestamp}.{miliseconds}
```

Örnek: `1774193804.813`

### X-IG-Bandwidth-* Header'ları

```http
X-IG-Bandwidth-Speed-Kbps: 6719.000
X-IG-Bandwidth-TotalBytes-B: 0
X-IG-Bandwidth-TotalTime-Ms: 0
```

Her request'te gönderilir; ağ kalitesi ölçümü amaçlıdır.

### X-IG-Salt-IDs

```
332016044,332020615
```

A/B test salt ID'leri. Tüm Hesaplar Merkezi endpoint'lerinde sabit.

---

## Gerekli Header'lar

Tüm Hesaplar Merkezi endpoint'leri aşağıdaki header'ları gerektirir:

```http
Authorization: Bearer IGT:2:{base64_encoded_user_session}
X-IG-App-ID: 567067343352427
X-IG-Device-ID: {device_uuid}
X-IG-Android-ID: {android_id}
X-IG-Family-Device-ID: {family_device_id}
IG-Intended-User-ID: {user_id}
IG-U-DS-User-ID: {user_id}
X-Bloks-Version-ID: cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d
X-Bloks-Is-Layout-RTL: false
X-Bloks-Prism-Colors-Enabled: true
X-Bloks-Prism-Button-Version: INDIGO_PRIMARY_BORDERED_SECONDARY
X-Bloks-Prism-Font-Enabled: true
X-Bloks-Prism-Extended-Palette-Indigo: true
X-Bloks-Prism-Extended-Palette-Red: true
X-Bloks-Prism-Extended-Palette-Rest-Of-Colors: true
X-Bloks-Prism-Extended-Palette-Polish-Enabled: false
X-Bloks-Prism-Extended-Palette-Gray: false
X-Bloks-Prism-Indigo-Link-Version: 1
X-Pigeon-Session-ID: UFS-{uuid}-0
X-Pigeon-Rawclienttime: {timestamp_float}
X-IG-App-Locale: tr_TR
X-IG-Device-Locale: tr_TR
X-IG-Mapped-Locale: tr_TR
X-IG-Timezone-Offset: 10800
X-IG-Capabilities: 3brTv10=
X-IG-Connection-Type: WIFI
X-IG-Device-Languages: {"system_languages":"tr-TR"}
X-FB-Connection-Type: WIFI
X-FB-Network-Properties: Wifi;Validated;
X-FB-Client-IP: True
X-FB-Server-Cluster: True
X-FB-HTTP-Engine: Tigon/MNS/TCP
Content-Type: application/x-www-form-urlencoded; charset=UTF-8
User-Agent: Instagram 415.0.0.36.76 Android (28/9; 240dpi; 720x1280; Asus; ASUS_I003DD; ASUS_I003DD; intel; tr_TR; 874816591)
Accept-Language: tr-TR, en-US
Accept-Encoding: zstd
```

---

## Authorization Token Formatı

```
Bearer IGT:2:{base64_encoded_json}
```

Decode edildiğinde şu JSON çıkar:

```json
{
  "ds_user_id": "33205094022",
  "sessionid": "33205094022%3AFw0zufjOQAH1om%3A25%3AAyg1v8aLUIa8m9o9rBaLsGmjqTw9wh9NvG6eSCoK1P"
}
```

---

## Request Body Formatı

Tüm Bloks endpoint'leri `application/x-www-form-urlencoded` formatında body kullanır:

```
params={JSON_ENCODED_PARAMS}&_uuid={device_id}&bk_client_context={JSON}&bloks_versioning_id={version}
```

**`params`** JSON yapısı:

```json
{
  "client_input_params": {
    "session_id": "...",
    "device_name": "...",
    "family_device_id": "..."
  },
  "server_params": {
    "account_type": 1,
    "account_id": "...",
    "INTERNAL_INFRA_screen_id": "...",
    "INTERNAL__latency_qpl_marker_id": 36707139,
    "INTERNAL__latency_qpl_instance_id": 200671806900000
  }
}
```

**`bk_client_context`** JSON yapısı:

```json
{
  "bloks_version": "cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d",
  "styles_id": "instagram",
  "theme_params": [
    {"value": ["three_neutral_gray"], "design_system_name": "XMDS"}
  ]
}
```

---

## Response Formatı (Bloks Tree DSL)

Instagram Bloks framework'ü response'ları **S-expression benzeri tree-based DSL** formatında döndürür.

### Genel Response Yapısı

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "node_id": "<bloks_tree_expression>"
      },
      "data": [],
      "props": [
        {"id": "-2676773183428017521", "name": "ttrc_instance_id"}
      ],
      "error_attribution": {
        "logging_id": "{...}",
        "source_map_id": "..."
      },
      "action": "<action_expression>"
    }
  },
  "status": "ok"
}
```

### Bloks DSL Operatörleri

Yakalanan traffic'te görülen operatörler:

| Operatör | Anlamı | Örnek |
|----------|--------|-------|
| `e2f` | Fonksiyon çağrısı (2 argüman) | `(e2f arg1 arg2)` |
| `e2a` | Atama / binding | `(e2a (key) value)` |
| `e1w` | Sequence / dizi | `(e1w expr1 expr2 ...)` |
| `e24` | Integer literal | `(e24 1)` |
| `e25` | Index reference | `(e25 0)` |
| `e29` | String concat | `(e29 "prefix#suffix" 1)` |
| `e3z` | Dialog builder | `(e3z (fom ...) ...)` |
| `e53` | No-op / empty action | `(e53, 1)` |
| `eud` | Number to string | `(eud 17841433300670636)` |
| `euh` | Boolean / condition | `(euh ...)` |
| `fom` | Object constructor | `(fom id args...)` |
| `fom 13799` | Alert dialog | `(fom 13799 40 "title" 35 "message" ...)` |
| `fom 13800` | Button | `(fom 13800 36 "label" 35 action)` |
| `dkc` | Map / dictionary | `(dkc key1 key2 ...)` `(dkc val1 val2 ...)` |
| `dk8` | List | `(dk8 item1 item2 ...)` |
| `dnt` | String node reference | `(dnt "node_id")` |
| `dnk` | Action handler reference | `(dnk "node_id")` |
| `dmj` | Map constructor with params | `(dmj id (key) val)` |
| `dnh` | Node handler | `(dnh "id" action)` |
| `dhv` | Raw string value | `(dhv "Cihaz Adi")` |
| `dzj` | Null check | `(dzj null val)` |
| `dzw` | Container / layout | `(dzw child1 child2 ...)` |
| `f4i` | Array builder | `(f4i (dkc ...) (dkc ...))` |
| `f4g` | String builder | `(f4g (dk8 ...))` |
| `f4k` | Tuple | `(f4k val1 val2 ...)` |
| `f43` | Logger / analytics | `(f43 "event_name" "param")` |
| `f6m` | Config / options | `(f6m 6 "key" value)` |
| `fgq` | Conditional | `(fgq cond then else)` |
| `fgu` | Log event | `(fgu source id type handler)` |
| `fgx` | Analytics event | `(fgx source id "event_name" handler)` |
| `fh0` | Network request builder | `(fh0 id1 id2 handler)` |
| `foe` | Container with animation | `(foe child animation_config)` |
| `fxl` | UUID generator / family device ID | `(fxl)` |
| `g6y` | Empty / null | `(g6y)` |
| `g8o` | Dialog with actions | `(g8o (button1) (button2) ...)` |
| `esn` | Callback chain | `(esn (expr1) (expr2) ...)` |
| `e2a` | Bind | `(e2a target value)` |
| `dey` | Debug log | `(dey "TAG" "message")` |

### Dialog Yapısı (Hata Mesajı Örneği)

`logout_session` response'unda görülen engelleme dialog'u:

```
(e3z
  (fom 13799 40 "Bu degisikligi su anda yapamazsin"
         35 "Cunku genellikle kullanmadigin bir cihazi kullandigini fark ettik..."
         36 (fom 13800 36 "Tamam"
                35 (dnk "node_id")
                48 (fom 13365 36 "#FF0064E0"
                       35 "#FF4BA9FE")))
  (fom 13808))
```

**Anlamı:**
- `fom 13799` = Alert dialog container
- Arg `40` = Başlık metni
- Arg `35` = İçerik metni
- Arg `36` = Buton (fom 13800)
- `fom 13365` = Renk konfigürasyonu (primary="#FF0064E0", secondary="#FF4BA9FE")

### Navigation Log Yapısı

```
(e2f
  (fh0 (e25 0) (e25 1) (fom 13704))
  (fgq (e25 0) (e25 1)
    (f6m 6 "app_id" (e25 2)))
  (dmj (e25 2) (f6m 6 "params"
    (fma (f4i (dkc "server_params" "client_input_params")
              (dkc (f4k (f4i (dkc "INTERNAL__latency_qpl_marker_id"
                               "INTERNAL__latency_qpl_instance_id")
                             (dkc (e25 0) (e25 1)))
                   (e25 3))
              (e25 4))))))
```

Bu yapı network request oluşturur: `fh0` = HTTP POST, `dmj` = parametre mapping, `fma` = form-encoded body.

### Cihaz Bilgisi Çıkarma Pattern'leri

Bloks tree'den cihaz bilgisi çıkarmak için:

1. **Cihaz adı:** `dhv("Asus ROG Phone 3 Strix ...")` veya düz string `"Asus ROG Phone 3 Strix"`
2. **Session ID:** Regex `"\d+:\d{10,}"` ile
3. **UUID:** Regex `"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-..."` ile
4. **is_active:** `"is_active": true/false` veya `46 0/1` (arg index)
5. **account_id:** `"account_id": "17841433300670636"`

---

## Script Kullanımı

### Kurulum

```bash
pip install curl_cffi cryptography
```

### Çalıştırma

```bash
python cihaz_listesi.py
```

Script sizden **Authorization token** isteyecek. Bunu mitmweb'den veya `hesaplar_merkezi/*.txt` dosyalarındaki şu satırdan kopyalayabilirsiniz:

```
authorization: Bearer IGT:2:eyJkc191c2VyX2lkIjoiMz...
```

### Örnek Çıktı

```
============================================================
  BULUNAN CIHAZLAR / SESSION'LAR
============================================================

  1. [+]  Xiaomi X3 NFC
     Session ID : 8:1771075430
     UUID       : EAAA5D43-A7B8-4C49-A46A-83782B85C4B6

  2. [-]  Asus ROG Phone 3 Strix
     Session ID : 28:1771074102
     UUID       : 8ED887C9-41C7-463F-8612-9CC61D92D109

  3. [-]  Asus
     Session ID : 14:1771074272
     UUID       : 661C8B1F-7F8B-458F-9AF5-1A7385EB4674
```

- `[+]` = Aktif oturum
- `[-]` = Pasif oturum

---

## Navigasyon Akışı

Yakalanan traffic'e göre Hesaplar Merkezi akışı:

```
Profil → Ayarlar → Hesaplar Merkezi → Güvenlik → Giriş Aktiviteleri
                                                         ↓
                                                  Cihaz Listesi
                                                         ↓
                                                  Cihaz Detayları
                                                         ↓
                                                  Oturum Kapatma (opsiyonel)
```

Her adımda `navigation.log` endpoint'i çağrılarak kullanıcı hareketi kaydedilir.

---

## Tespit Edilen Kullanıcı Bilgileri

| Alan | Değer |
|------|-------|
| User ID | `33205094022` |
| Account ID | `17841433300670636` |
| Cihaz | Asus ASUS_I003DD (emülatör) |
| Android API | 28 (Android 9) |
| App Version | 415.0.0.36.76 |
| Version Code | 874816591 |
| Bloks Version | `cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d` |
| App ID | `567067343352427` |

---

## Oturum Yönetimi Kuralları

### Header Değişim Döngüsü

Her request/response döngüsünde aşağıdaki header'lar güncellenir:

```
Request                         Response
-------                         --------
X-Mid: aYSq...          -->     ig-set-x-mid: ab_CgA...
IG-U-RUR: CLN,...        -->     ig-set-ig-u-rur: CLN,...
X-Pigeon-Rawclienttime  -->     (değişmez)
X-Pigeon-Session-ID     -->     (değişmez, app restart'a kadar sabit)
```

### Authorization Token Geçerlilik

```
Bearer IGT:2:eyJkc191c2VyX2lkIjoiMzMyMDUwOTQwMjIi...
```

- Token, tüm Hesaplar Merkezi flow'u boyunca sabit kalır
- Logout edilene kadar geçerlidir
- `ig-set-ig-u-ds-user-id` her response'ta tekrar döner (doğrulama amaçlı)

### Bot Tespit Mekanizmaları

Yakalanan traffic'te görülen bot tespit bileşenleri:

1. **X-Meta-USDID** — Cihaz attestation imzası (Play Integrity API)
2. **X-Meta-ZCA** — Cihaz bütünlük payload'u (ADB/batarya/durum bilgisi)
3. **X-IG-Bandwidth-*** — Ağ kalitesi ölçümü
4. **X-Network-Signal** — Sinyal gücü göstergesi
5. **X-Pigeon-*** — Pigeon tracking sistemi
6. **/rmd** — Remote Module Download (bot tespit kurallarını indirir)
7. **WYLI_SECURED_ACTION_BLOCKED** — Şüpheli cihaz engelleme

### Account Type Değerleri

`server_params` içindeki `account_type` değeri:

| Değer | Anlam |
|-------|-------|
| 1 | Instagram hesabı |
| 2 | Facebook hesabı (bağlı) |
| 3 | Threads hesabı |

### INTERNAL_INFRA_screen_id Değerleri

| Değer | Ekran |
|-------|-------|
| `login_activities` | Giriş Aktiviteleri |
| `DEVICE_DETAILS` | Cihaz Detayları |
| `password_change` | Şifre Değiştirme |

### Response Status Kodları

| Kod | Anlam |
|-----|-------|
| 200 | Başarılı (response her zaman JSON) |
| 400 | Eksik/hatalı parametre |
| 404 | Endpoint bulunamadı veya payload null |
| 429 | Rate limiting |

### Bloks Stack Bilgisi

- **`x-stack: distillery`** — Instagram uygulama sunucuları
- **`x-stack: www`** — Web sunucuları (sadece `/rmd` endpoint'inde)
- **`x-ig-origin-region: cln`** — Sunucu bölge kodu (Colombia → CLN)
- **`x-ig-push-state: experimental`** — Push state (c2 / experimental)

### X-FB-Request-Analytics-Tags

Her request'te gönderilir:

```json
{
  "network_tags": {
    "product": "567067343352427",
    "surface": "undefined",
    "request_category": "api",
    "purpose": "fetch",
    "retry_attempt": "0"
  }
}
```

### INTERNAL__latency_qpl_* Parametreleri

Her request'te performans ölçümü için gönderilir:

- `INTERNAL__latency_qpl_marker_id: 36707139` — Sabit marker ID
- `INTERNAL__latency_qpl_instance_id: 200671806900000` — Dinamik instance ID (her request'te artar)

### Content-Type Karşılaştırması

| Endpoint Türü | Content-Type |
|---------------|-------------|
| `bloks/apps` | `application/x-www-form-urlencoded; charset=UTF-8` |
| `bloks/async_action` | `application/x-www-form-urlencoded; charset=UTF-8` |
| `/rmd` | (body yok, query parametreleri) |

### Bloks Apps vs Async Action Farkı

| Tür | Path | Döndürdüğü |
|-----|------|-----------|
| `bloks/apps` | `/api/v1/bloks/apps/{app_id}/` | Layout + UI tree |
| `bloks/async_action` | `/api/v1/bloks/async_action/{action_id}/` | Action sonucu (değişiklik) |

### X-IG-Intended-User-ID vs IG-U-DS-User-ID

| Header | Açıklama |
|--------|----------|
| `IG-Intended-User-ID` | İsteği gönderen kullanıcının ID'si |
| `IG-U-DS-User-ID` | Oturum açmış kullanıcının ID'si |

Genellikle aynı değere sahiptirler. Farklı olması durumunda hesap geçişi yapılmış demektir.

### Cross-Origin Header'ları

Her response'ta güvenlik header'ları döner:

```http
cross-origin-embedder-policy-report-only: require-corp;report-to="coep"
cross-origin-resource-policy: cross-origin
cross-origin-opener-policy: same-origin-allow-popups;report-to="coop"
x-content-type-options: nosniff
x-xss-protection: 0
strict-transport-security: max-age=31536000
```

### Cache Kontrolü

```http
cache-control: private, no-cache, no-store, must-revalidate
pragma: no-cache
expires: Sat, 01 Jan 2000 00:00:00 GMT
```

Tüm endpoint'ler cache edilmemiştir.

### CSP (Content Security Policy)

Her response'ta dönen CSP header'ı:

```http
content-security-policy: report-uri https://www.instagram.com/security/csp_report/;
  default-src 'self' https://www.instagram.com;
  img-src data: blob: https://*.fbcdn.net https://*.instagram.com https://*.cdninstagram.com https://*.facebook.com https://*.fbsbx.com https://*.threads.net https://*.threads.com https://*.giphy.com;
  font-src data: https://*.fbcdn.net https://*.instagram.com https://*.cdninstagram.com;
  media-src 'self' blob: https://www.instagram.com https://*.cdninstagram.com https://*.fbcdn.net;
  manifest-src 'self' https://www.instagram.com;
  script-src 'self' https://instagram.com https://www.instagram.com https://*.www.instagram.com https://*.cdninstagram.com wss://www.instagram.com https://*.facebook.com https://*.fbcdn.net https://*.facebook.net 'unsafe-inline' 'unsafe-eval' blob:;
  style-src 'self' https://*.www.instagram.com https://www.instagram.com 'unsafe-inline';
  connect-src 'self' https://instagram.com https://www.instagram.com https://*.www.instagram.com https://graph.instagram.com https://*.graph.instagram.com https://i.instagram.com/graphql_www https://graphql.instagram.com https://*.cdninstagram.com https://api.instagram.com https://i.instagram.com https://*.i.instagram.com https://*.od.instagram.com https://i.threads.net https://i.threads.com https://*.od.threads.net https://*.od.threads.com wss://www.instagram.com wss://edge-chat.instagram.com https://*.facebook.com https://*.fbcdn.net https://*.facebook.net chrome-extension://boadgeojelhgndaghljhdicfkmllpafd blob:;
  worker-src 'self' blob: https://www.instagram.com;
  frame-src 'self' https://instagram.com https://www.instagram.com https://*.instagram.com https://staticxx.facebook.com https://www.facebook.com https://web.facebook.com https://connect.facebook.net https://m.facebook.com https://*.fbsbx.com;
  object-src 'none';
  upgrade-insecure-requests
```

İzinli domain'ler:

- `*.fbcdn.net`, `*.cdninstagram.com` — CDN
- `i.instagram.com`, `*.i.instagram.com` — API
- `*.facebook.com`, `*.facebook.net` — Meta servisleri
- `*.threads.net`, `*.threads.com` — Threads entegrasyonu
- `*.giphy.com` — GIF servisi
- `boadgeojelhgndaghljhdicfkmllpafd` — Chrome extension (Tigon debug)

### Report-To

Her response'ta döner (1-9.txt):

```http
report-to: {"group":"coep","max_age":86400,"endpoints":[{"url":"/security/coep_report/"}]},{"group":"coop","max_age":86400,"endpoints":[{"url":"/security/coop_report/"}]}
```

`/rmd` endpoint'inde farklı format (10.txt):

```http
report-to: {"max_age":2592000,"endpoints":[{"url":"https://www.facebook.com/browser_reporting/coop/?minimize=0"}],"group":"coop_report","include_subdomains":true},{"max_age":259200,"endpoints":[{"url":"https://www.instagram.com/error/ig_web_error_reports/?brsid=7620106612839817736&cpp=C3&cv=1035702547&st=1774194327072"}]},{"max_age":21600,"endpoints":[{"url":"https://www.instagram.com/error/ig_web_error_reports/"}],"group":"permissions_policy"}
```

### Reporting-Endpoints

Sadece `/rmd` endpoint'inde döner (10.txt):

```http
reporting-endpoints: coop_report="https://www.facebook.com/browser_reporting/coop/?minimize=0",
  default="https://www.instagram.com/error/ig_web_error_reports/?brsid=7620106612839817736&cpp=C3&cv=1035702547&st=1774194327072",
  permissions_policy="https://www.instagram.com/error/ig_web_error_reports/"
```

### X-FB-Client-IP-Forwarded

Her response'ta döner. Kullanıcının public IP adresini gösterir:

```http
x-fb-client-ip-forwarded: 31.223.3.110
```

### X-FB-Server-Cluster-Forwarded

Her response'ta döner. İşleyen sunucu kümesini gösterir:

```http
x-fb-server-cluster-forwarded: ist1c02
```

`ist1c02` = Istanbul cluster 02 (coğrafi konuma göre değişir).

### X-Perf-Stats

Performans ölçüm header'ı. Format: `{marker_id};{qpl_instance_id};{elapsed_us}`

```http
x-perf-stats: 24427362;22981;66027
x-perf-stats: 190389744;92977;2468103
x-perf-stats: 28461033;31178;2789324
```

| Değer | Anlamı |
|-------|--------|
| Birinci sayı | QPL marker ID |
| İkinci sayı | QPL instance ID |
| Üçüncü sayı | Geçen süre (mikrosaniye) |

Örnek: `x-perf-stats: 190389744;92977;2468103` = ~2.47 saniye işlem süresi (login_activities ~600KB response).

### X-IG-Capacity-Level

Sunucu kapasite seviyesi:

```http
x-ig-capacity-level: 0
```

| Değer | Anlamı |
|-------|--------|
| 0 | Normal kapasite |
| 1+ | Yüksek yük (rate limiting etkin) |

### X-IG-Peak-V2 / X-IG-Peak-Time

Zirve kullanım metrikleri:

```http
x-ig-peak-v2: 1
x-ig-peak-time: 1
```

Genellikle sabit değerler. Yük testi amaçlı gönderilir.

### Alt-Svc

HTTP/3 (QUIC) protokol desteği bildirimi:

```http
alt-svc: h3=":443"; ma=86400
```

- `h3` = HTTP/3 protokolü
- `ma=86400` = 86400 saniye (24 saat) boyunca geçerli

### X-FB-Connection-Quality

Bağlantı kalitesi ölçümü:

```http
x-fb-connection-quality: EXCELLENT; q=0.9, rtt=20, rtx=0, c=83, mss=1392, tbw=85154, tp=-1, tpl=-1, uplat=231, ullat=4
```

| Parametre | Anlamı |
|-----------|--------|
| `q` | Kalite skoru (0-1) |
| `rtt` | Round-trip time (ms) |
| `rtx` | Retransmit sayısı |
| `c` | Kullanılan connection sayısı |
| `mss` | Maximum segment size (bytes) |
| `tbw` | Toplam yazılan byte |
| `uplat` | Upload latency (ms) |
| `ullat` | Uplink latency (ms) |

Örnek değerler:
```
EXCELLENT; q=0.9, rtt=20, rtx=0, c=83, mss=1392, tbw=85154, tp=-1, tpl=-1, uplat=231, ullat=4
EXCELLENT; q=0.9, rtt=25, rtx=0, c=87, mss=1392, tbw=88028, tp=-1, tpl=-1, uplat=2547, ullat=4
EXCELLENT; q=0.9, rtt=11, rtx=0, c=16, mss=1392, tbw=3456, tp=-1, tpl=-1, uplat=3492, ullat=0
```

### X-FB-Debug

Sadece `/rmd` endpoint'inde döner (10.txt):

```http
x-fb-debug: AYweAG7cXOyEx7g+2k0L+3Wd1tCuQ+WcuRLBgB4v7AVXr/DNowBa4a/EytN3TBWg+epT+7k9JihFs7Xb3iOdMg==
```

Facebook sunucu hata ayıklama hash'i. Production'da kullanılmaz.

### /rmd Endpoint'ine Özel Header'lar

`/rmd` endpoint'i www stack kullandığı için diğer endpoint'lerden farklı header'lar döndürür:

```http
x-stack: www
x-fb-debug: AYweAG7c...
content-security-policy: default-src 'self';script-src 'self';...
x-frame-options: DENY
document-policy: force-load-at-top
document-policy: include-js-call-stacks-in-crash-reports
permissions-policy: accelerometer=(), camera=(), microphone=(), ...
origin-agent-cluster: ?1
strict-transport-security: max-age=31536000; preload; includeSubDomains
cross-origin-resource-policy: same-origin
cross-origin-embedder-policy: require-corp
cross-origin-opener-policy: same-origin-allow-popups
```

### X-IG-Push-State Değişkenliği

Bu header farklı endpoint'lerde farklı değer döndürür:

| Endpoint | x-ig-push-state |
|----------|----------------|
| navigation.log (1.txt, 2.txt) | `c2` |
| login_activities (3.txt) | `experimental` |
| device_management (6.txt) | `c2` |
| logout_session (7.txt) | `c2` |

### Permissions-Policy (10.txt)

Sadece `/rmd` endpoint'inde döner:

```http
permissions-policy: accelerometer=(), attribution-reporting=(), autoplay=(), bluetooth=(), camera=(), ch-device-memory=(), ch-downlink=(), ch-dpr=(), ch-ect=(), ch-rtt=(), ch-save-data=(), ch-ua-arch=(), ch-ua-bitness=(), ch-viewport-height=(), ch-viewport-width=(), ch-width=(), clipboard-read=(), clipboard-write=(), compute-pressure=(), display-capture=(), encrypted-media=(), fullscreen=(self), gamepad=(), geolocation=(), gyroscope=(), hid=(), idle-detection=(), interest-cohort=(), keyboard-map=(), local-fonts=(), magnetometer=(), microphone=(), midi=(), otp-credentials=(), payment=(), picture-in-picture=(), private-state-token-issuance=(), publickey-credentials-get=(), screen-wake-lock=(), serial=(), shared-storage=(), shared-storage-select-url=(), private-state-token-redemption=(), usb=(), unload=(self), window-management=(), xr-spatial-tracking=();report-to="permissions_policy"
```

### Document-Policy (10.txt)

Sadece `/rmd` endpoint'inde döner:

```http
document-policy: force-load-at-top
document-policy: include-js-call-stacks-in-crash-reports
```

### Logout Session — WYLI_SECURED_ACTION_BLOCKED Detayı

7.txt'deki response'da `action` içindeki tam Bloks DSL:

```
(e1w
  (e24
    (e2f
      (e3z
        (fom 13799 40 "Bu degisikligi su anda yapamazsin"
               35 "Cunku genellikle kullanmadigin bir cihazi kullandigini fark ettik ve hesabini guvende tutmamiz gerekiyor.\n\nBu cihazi bir sure kullandiktan sonra bu degisikligi yapmana izin verecegiz."
               36 (fom 13800 36 "Tamam"
                      35 (dnk "1zrymrwwi3")
                      48 (fom 13365 36 "#FF0064E0"
                             35 "#FF4BA9FE")))
        (fom 13808))
      (e2f
        (fgx 688270439 0 "WYLI_SECURED_ACTION_BLOCKED" (fom 13747))
        (fgu 688270439 0 2 (fom 13704)))))
  (e25 0))
```

**Detaylı açıklama:**

- `fgx 688270439 0 "WYLI_SECURED_ACTION_BLOCKED"` — WYLI (Would You Like It) güvenlik modülü engelleme event'i
- `fgu 688270439 0 2` — Log event'i (type=2 = BLOCKED)
- `fom 13747` — Event handler
- `fom 13704` — Action executor

### Logout Session — error_attribution

7.txt'deki response'ta:

```json
"error_attribution": {
  "logging_id": "{\"callsite\":\"{\\\"product\\\":\\\"login_activities\\\",\\\"feature\\\":\\\"com.bloks.www.fx.settings.security.logout_session\\\",\\\"integration\\\":\\\"bloks_screen\\\",\\\"oncall\\\":\\\"session_settings\\\"}\",\"push_phase\":\"C3\",\"version\":1,\"request_id\":\"A98-JKxg9lkq9CL46eFWrMa\",\"www_revision\":1035702547}",
  "source_map_id": "C6s6aFIT"
}
```

Bu obje hatanın kaynağını belirtir:

| Alan | Değer | Anlamı |
|------|-------|--------|
| `product` | `login_activities` | Ürün modülü |
| `feature` | `com.bloks.www.fx.settings.security.logout_session` | Çağrılan feature |
| `integration` | `bloks_screen` | Entegrasyon tipi |
| `oncall` | `session_settings` | Sorumlu oncall ekibi |
| `push_phase` | `C3` | Deployment phase |
| `www_revision` | `1035702547` | Server revision ID |

### Login Activities Response — data[] Array

3.txt'deki gerçek response'ta `data` array'i boştur:

```json
"data": []
```

MD'deki örnek yanlıştı (gerçek veride cihaz bilgileri `ft` objesinde saklanır, `data` array'inde değil).

### Login Activities Response — Ham Veri (3.txt, ilk 2000 karakter)

3.txt'deki gerçek response'tan ilk bölüm:

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1z4rcsmzyn": "\t(dnh \"1z4rcsmz3g\" (f6m 6))",
        "1z4rcsmzyo": "\t(e2f (e1w (e24 (e2f (fh0 (e25 0) (e25 1) (fom 13704)) (fgq (e25 0) (e25 1) (f6m 6 \"app_id\" (e25 2))) (dmj (e25 2) (f6m 6 \"params\" (fma (f4i (dkc \"server_params\" \"client_input_params\") (dkc (f4k (f4i (dkc \"INTERNAL__latency_qpl_marker_id\" \"INTERNAL__latency_qpl_instance_id\") (dkc (e25 0) (e25 1))) (e25 3)) (e25 4))))) (fom 16131 36 ...)) 36707139 200671806904106 \"com.bloks.www.fx.settings.navigation.log\" (f4i (dkc \"event\" \"node_id\" \"screen_id\") (dkc \"setting_back_button\" \"login_activities\" \"fx.settings.device_management\")) ...)",
        "1z4rcsmzym": "\t(e2a (euh (fme (f4g (dk8 (dnt \"1z4rcsmw05\") (e29 \"1z4rcsmx2n#0\" 1)) \"family_device_id\")) 0) (dzw (fom 13784 38 (fom 13901 35 (dnk \"1z4rcsmzyn\")) 35 \"com.bloks.www.fx.settings.device_management\" 49 719983200 45 \"DEVICE_DETAILS\" 46 0 42 (dkc (fom 15932 36 \"none\" 40 (dnk \"1z4rcsmzyo\"))) 56 (e24 (f6m 6))) (fom 16087 38 (e24 (f6m 6))) (f6m 6 \"params\" (fma (f4i (dkc \"server_params\" \"client_input_params\") (dkc (f4i (dkc \"account_id\" \"account_type\" \"is_active\" \"INTERNAL_INFRA_screen_id\") (dkc \"17841433300670636\" 1 true \"DEVICE_DETAILS\")) (f4i (dkc \"device_name\" \"family_device_id\" \"session_id\") (dkc (f4g (dk8 (dnt \"...\")))))))))"
      },
      "data": [],
      "props": [{"id": "-2676773183428017521", "name": "ttrc_instance_id"}],
      "error_attribution": {
        "logging_id": "{\"callsite\":\"{\\\"product\\\":\\\"fx_accounts_center_settings\\\",\\\"feature\\\":\\\"com.bloks.www.fx.settings.security.login_activities\\\",\\\"integration\\\":\\\"bloks_screen\\\",\\\"oncall\\\":\\\"login_activities\\\"}\",\"push_phase\":\"C3\",\"version\":1,\"request_id\":\"A_i6PcRPX_zNeJXz3dNZcBC\",\"www_revision\":1035703553}",
        "source_map_id": "JyIE0xYx"
      },
      "action": "\t(e53, 1)"
    }
  },
  "status": "ok"
}
```

### Device Management Response — Ham Veri (6.txt, ilk 2000 karakter)

6.txt'deki response'tan ilk bölüm:

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1zqzn692go": "\t(dnh \"1zqzn6927d\" (f6m 6))",
        "1zqzn692gp": "\t(e2f (e1w (dnk \"1zqzn692gq\") 36707139 202413860300134 \"com.bloks.www.fx.settings.navigation.log\" (f4i (dkc \"event\" \"node_id\" \"screen_id\") (dkc \"setting_back_button\" \"password_change\" \"fx.settings.security.change_password\")) (f6m 6 \"session_id\" (dnt \"1zqzn6923k\")) \"current-screen\" (f6m 6) (e24 1) (e24 1) (dkc)) (dzt (fom 16088) (e25 0)))",
        "1zqzn692h7": "\t(e2f (e1w (dnk \"1zqzn692gq\") 36707139 202413860300206 \"com.bloks.www.fx.settings.security.logout_session\" (f4i (dkc \"account_id\" \"account_type\" \"expand_sessions_on_fdid\" \"machine_id\" \"requested_screen_component_type\") (dkc (eud 17841433300670636) 1 true null null)) (f4i (dkc \"logout_all\" \"session_ids\" \"family_device_id\") (dkc false (dkc \"20:1774193348\") (fxl))) \"current-screen\" (f6m 6) (e24 (e2f (foe (dnh \"1zqzn6929c\" (f6m 6)) (fom 16269 35 3000 42 200 36 200 43 (fom 14009 35 0.14 38 1 36 0.34 40 1) 38 (fom 14009 35 0.45 38 0.1 36 0.2 40 1) 41 (e24 (dhv \"Asus ROG Phone 3 Strix \\u00fc... (truncated)"
      }
    }
  },
  "status": "ok"
}
```

### Logout Session Response — Ham Veri (7.txt, tam)

7.txt'deki response'ta Bloks payload'un tamamı (1189 byte):

```json
{
  "layout": {
    "bloks_payload": {
      "ft": {
        "1zrymrwwi3": "\t(e1w (e24 (dzj null (e25 0))) (e25 1))"
      },
      "data": [],
      "props": [{"id": "5948665111917043230", "name": "ttrc_instance_id"}],
      "error_attribution": {
        "logging_id": "{\"callsite\":\"{\\\"product\\\":\\\"login_activities\\\",\\\"feature\\\":\\\"com.bloks.www.fx.settings.security.logout_session\\\",\\\"integration\\\":\\\"bloks_screen\\\",\\\"oncall\\\":\\\"session_settings\\\"}\",\"push_phase\":\"C3\",\"version\":1,\"request_id\":\"A98-JKxg9lkq9CL46eFWrMa\",\"www_revision\":1035702547}",
        "source_map_id": "C6s6aFIT"
      },
      "action": "\t(e1w (e24 (e2f (e3z (fom 13799 40 \"Bu degisikligi su anda yapamazsin\" 35 \"Cunku genellikle kullanmadigin bir cihazi kullandigini fark ettik ve hesabini guvende tutmamiz gerekiyor.\\n\\nBu cihazi bir sure kullandiktan sonra bu degisikligi yapmana izin verecegiz.\" 36 (fom 13800 36 \"Tamam\" 35 (dnk \"1zrymrwwi3\") 48 (fom 13365 36 \"#FF0064E0\" 35 \"#FF4BA9FE\")) 42 0) (fom 13808)) (e2f (fgx 688270439 0 \"WYLI_SECURED_ACTION_BLOCKED\" (fom 13747)) (fgu 688270439 0 2 (fom 13704))))) (e25 0))"
    }
  },
  "status": "ok"
}
```

### Content-Language Header

Her response'ta döner:

```http
content-language: tr
```

### Vary Header

Her response'ta döner:

```http
vary: Accept-Language, Cookie, Accept-Encoding
```

### IG-U-DS-User-ID (Response Header)

Her response'ta döner. Session'ın doğrulandığını gösterir:

```http
ig-set-ig-u-ds-user-id: 33205094022
```

Boş olması durumunda (login başarısız):

```http
ig-set-ig-u-ds-user-id:
```

### X-IG-Request-Elapsed-Time-Ms

Her response'ta döner. Sunucu tarafında geçen işlem süresi (milisaniye):

```http
x-ig-request-elapsed-time-ms: 66
x-ig-request-elapsed-time-ms: 323
x-ig-request-elapsed-time-ms: 2468
x-ig-request-elapsed-time-ms: 2790
x-ig-request-elapsed-time-ms: 66027
```

| Endpoint | Elapsed (ms) | Anlam |
|----------|-------------|-------|
| navigation.log | 66 | Basit log, hızlı |
| meta_security_checkup | 56-141 | Hafif işlem |
| device_management | 323 | Cihaz detayları |
| login_activities | 2468 | Büyük response (~600KB) |
| logout_session | 2790 | Güvenlik kontrolü dahil |
| navigation.log (identity_selection) | 66027 | Kimlik doğrulama dahil |

### IG-U-IG-Direct-Region-Hint, IG-U-SHBID, IG-U-SHBTS

Her response'ta döner ama genellikle boştur:

```http
ig-set-ig-u-ig-direct-region-hint:
ig-set-ig-u-shbid:
ig-set-ig-u-shbts:
```

- `ig-direct-region-hint` — DM sunucu bölge ipucu
- `shbid` — Shared Business ID (business hesaplar için)
- `shbts` — Shared Business Token Stamp

### X-AED Header

Her response'ta döner:

```http
x-aed: 780
```

Uygulama deneyim skoru. Tüm Hesaplar Merkezi endpoint'lerinde sabit (`780`).

### X-Frame-Options

Her response'ta döner:

```http
x-frame-options: SAMEORIGIN
```

`/rmd` endpoint'inde farklı:

```http
x-frame-options: DENY
```

### HTTP Protocol Bilgisi

Tüm endpoint'ler HTTP/2.0 kullanır:

```
HTTP/2.0 200
```

Sadece header'da belirtilir, body'de yok.

### API Path Pattern'leri

| Pattern | Tür | Örnek |
|---------|-----|-------|
| `/api/v1/bloks/apps/{app_id}/` | Sorgu/Layout | login_activities, device_management |
| `/api/v1/bloks/async_action/{action_id}/` | Aksiyon | navigation.log, logout_session, meta_security_checkup |
| `/rmd?...` | Module Download | Bot tespit modülleri |

### 10.txt RMD Response Headers (tam)

```http
HTTP/2.0 200
vary: Accept-Encoding
content-type: application/json; charset=utf-8
reporting-endpoints: coop_report="https://www.facebook.com/browser_reporting/coop/?minimize=0", default="https://www.instagram.com/error/ig_web_error_reports/?brsid=7620106612839817736&cpp=C3&cv=1035702547&st=1774194327072", permissions_policy="https://www.instagram.com/error/ig_web_error_reports/"
report-to: {"max_age":2592000,...}
content-security-policy: default-src 'self';script-src 'self';style-src 'self';...
x-frame-options: DENY
document-policy: force-load-at-top
document-policy: include-js-call-stacks-in-crash-reports
permissions-policy: accelerometer=(), camera=(), microphone=(), ...
cross-origin-resource-policy: same-origin
cross-origin-embedder-policy: require-corp
cross-origin-opener-policy: same-origin-allow-popups
pragma: no-cache
cache-control: private, no-cache, no-store, must-revalidate
expires: Sat, 01 Jan 2000 00:00:00 GMT
x-content-type-options: nosniff
x-xss-protection: 0
origin-agent-cluster: ?1
strict-transport-security: max-age=31536000; preload; includeSubDomains
x-stack: www
x-fb-debug: AYweAG7c...
date: Sun, 22 Mar 2026 15:45:27 GMT
x-fb-client-ip-forwarded: 31.223.3.110
x-fb-server-cluster-forwarded: ist1c02
alt-svc: h3=":443"; ma=86400
content-length: 208
```

### Cihaz Listesi Script — Çalıştırma Akışı

```
1. Kullanıcıdan Authorization token alınır
2. Token decode edilir → ds_user_id çıkar
3. login_activities endpoint'i çağrılır
4. Response Bloks tree formatında parse edilir
5. Cihaz isimleri, session ID'ler, UUID'ler çıkarılır
6. is_active durumuna göre [+] veya [-] gösterilir
7. Opsiyonel: device_management endpoint'i çağrılır
8. Response JSON dosyasına kaydedilir
```

### Bloks Version Değişkenliği

`X-Bloks-Version-ID` ve `bloks_versioning_id` değerleri uygulama sürümüne bağlıdır:

| App Version | Bloks Version |
|-------------|---------------|
| 415.0.0.36.76 | `cde38ed121b450d263742dc90efbd3d862247135473330574c1e5f63a6afd97d` |
| Güncelleme sonrası | Değişir (mitmweb ile tekrar yakalanmalı) |

### QPL Marker ID

Tüm Hesaplar Merkezi endpoint'lerinde sabit:

```
INTERNAL__latency_qpl_marker_id: 36707139
```

Bu ID, performans takibi için kullanılan QPL (Quick Performance Logging) marker'ıdır. Farklı feature'lar farklı marker ID kullanabilir.

### Network Signal Format

Sadece device_management ve logout_session endpoint'lerinde gönderilir:

```http
x-network-signal: 02:00:00:00:01:00
```

İlk byte (`02`) sinyal kalitesini, son byte bağlantı tipini belirtir.

### IG-U-Salt-IDs vs X-IG-Salt-IDs

Bu header sadece request'te gönderilir, response'ta dönmez:

```http
# Request'te
x-ig-salt-ids: 332016044,332020615

# Response'ta yok
```

### Entry Point Değerleri

Navigation log `server_params` içindeki `entrypoint` değeri:

| entrypoint | Anlamı |
|------------|--------|
| `app_settings` | Uygulama ayarlarından giriş |

### CAA Login Fallback

3.txt'deki login_activities response'unda `data` array'inde görülen:

```json
{"id": "1z4rcsmzyn", "type": "gs", "data": {"key": "CAA_LOGIN_FALLBACK:fallback_triggered", "mode": "d", "initial": false}}
```

Bu, CAA (Connected Accounts & Authentication) login fallback durumunu takip eden bir global state'dir. `initial: false` değer, fallback'in henüz tetiklenmediğini gösterir.

---

## Notlar

- `device_management` endpoint'i henüz tam parse edilememiştir. Bloks tree formatı karmaşık olduğu için cihaz isimleri regex ile çıkarılmaktadır.
- `logout_session` endpoint'i şüpheli cihazlarda **"WYLI_SECURED_ACTION_BLOCKED"** hatası döndürür.
- `meta_security_checkup.write_status` genellikle navigation log ile birlikte gönderilir ve boş response döndürür.
- `/rmd` endpoint'i Remote Module Download amaçlıdır ve bot tespiti ile ilgili modülleri indirir. Authorization gerektirmez, token query string'de gönderilir.
- Tüm endpoint'ler HTTPS/2.0 protokolü kullanır.
- Rate limiting mevcuttur; çok hızlı istek göndermek hesabı geçici olarak kısıtlayabilir.
- `x-ig-is-foldable: false` header'ı cihazın katlanabilir olup olmadığını belirtir.
- `X-IG-Device-Languages` header'ı `{"system_languages":"tr-TR"}` formatında cihaz dil ayarını bildirir.
- `X-Tigon-Is-Retry: False` — Facebook'un Tigon HTTP engine'inin retry durumunu belirtir.
- Bloks version ID (`cde38ed...`) uygulama sürümüne bağlıdır; güncelleme sonrası değişebilir.
- `profile_identifier` değeri Accounts Center içindir ve her hesap için farklıdır.
