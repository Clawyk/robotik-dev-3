# RectangleArea ROS 2 Servis Ödevi

Bu depo, ROS 2 servis mimarisini uygulayan `alan_interfaces` (özel servis arayüzü) ve `alan_py` (sunucu ve istemci düğümleri) paketlerini içerir.

## Paket Yapısı

```text
.
├── alan_interfaces/
│   ├── CMakeLists.txt
│   ├── package.xml
│   └── srv/
│       └── RectangleArea.srv
├── alan_py/
│   ├── alan_py/
│   │   ├── __init__.py
│   │   ├── rectangle_area_client.py
│   │   └── rectangle_area_server.py
│   ├── resource/
│   │   └── alan_py
│   ├── package.xml
│   ├── setup.cfg
│   └── setup.py
├── .gitignore
└── README.md
```

## Servis Arayüzü (`RectangleArea.srv`)

`alan_interfaces/srv/RectangleArea.srv` dosyasında istek olarak `width` ve `height`, yanıt olarak `area` ve bonus gereksinim olan `bool success` tanımlanmıştır. Negatif değer gönderildiğinde servis isteği reddeder (`area: 0.0`, `success: false`).

```text
float64 width
float64 height
---
float64 area
bool success
```

## Kurulum ve Derleme

Paketleri ROS 2 çalışma alanınızın (`~/ros2_ws/src`) içine kopyalayıp derleyin:

```bash
cp -r alan_interfaces alan_py ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source install/setup.bash
```

Servis arayüzünün tanındığını doğrulamak için:

```bash
ros2 interface show alan_interfaces/srv/RectangleArea
```

## Çalıştırma Komutları

### 1. Sunucu Düğümünü Başlatma (Terminal 1)

```bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_sunucu
```

### 2. İstemci Düğümü ile Çağırma (Terminal 2)

**Geçerli (pozitif) değerlerle:**

```bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_istemci 5 4
```

**Negatif değer ile (Bonus doğrulaması):**

```bash
ros2 run alan_py alan_istemci -3 4
```

## `ros2 service call` ile Doğrulama

Sunucu çalışırken komut satırından doğrudan servis çağrısı yapılabilir:

### Pozitif Değer Çağrısı

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 6.5, height: 4.0}"
```

Örnek çıktı:

```text
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=6.5, height=4.0)

response:
alan_interfaces.srv.RectangleArea_Response(area=26.0, success=True)
```

### Negatif Değer Çağrısı (Bonus: Reddedilme Durumu)

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: -2.0, height: 4.0}"
```

Örnek çıktı:

```text
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=-2.0, height=4.0)

response:
alan_interfaces.srv.RectangleArea_Response(area=0.0, success=False)
```

## Terminal Ekran Görüntüsü

> **Not:** ROS 2 ortamında sunucu, istemci ve `ros2 service call` komutlarını çalıştırdıktan sonra aldığınız terminal ekran görüntüsünü `terminal_cikti.png` olarak bu klasöre ekleyebilirsiniz:
>
> ```markdown
> ![Terminal Çıktısı](terminal_cikti.png)
> ```

## GitHub ile Yükleme

```bash
git init
git add .
git commit -m "Ödev: RectangleArea servisi"
git branch -M main
git remote add origin https://github.com/KULLANICI_ADI/servis_odev.git
git push -u origin main
```
